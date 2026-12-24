#!/usr/bin/env bash
# Reindex, verify and publish Halcyon APK repositories to Cloudflare R2.
set -euo pipefail

usage() {
    cat <<EOF
Usage: $0 [-n] [CATEGORY...]

Reindex and publish CATEGORY (for example halcyon-core, halcyon-extra or
halcyon-core/debug). With no CATEGORY, publishes halcyon-core and
halcyon-extra.

Options:
  -n, --dry-run   Build and verify indexes, but only show remote changes
  -h, --help      Show this help

Environment:
  ARCH=x86_64                 Architecture (default: apk --print-arch)
  REMOTE=halcyon:halcyon-repo rclone remote and bucket
  FORCE=1                     Re-upload packages even if they already exist
  VERIFY=0                    Skip apk verification of the signed index
  SYNC_REMOTE=0               Do not seed local repo from the remote index
  PURGE=1 CF_ZONE_ID=... CF_API_TOKEN=...
                              Purge the two index URLs via Cloudflare API
  PUBKEY=PATH                 Public key to upload (default: signing key + .pub)
EOF
}

DRY_RUN=0
while [ $# -gt 0 ]; do
    case "$1" in
        -n|--dry-run)
            DRY_RUN=1
            shift
            ;;
        -h|--help)
            usage
            exit 0
            ;;
        --)
            shift
            break
            ;;
        -*)
            echo "error: unknown option: $1" >&2
            usage >&2
            exit 2
            ;;
        *)
            break
            ;;
    esac
done

cd "$(dirname "$0")"

if [ $# -eq 0 ]; then
    set -- halcyon-core halcyon-extra
fi

ARCH=${ARCH:-$(apk --print-arch)}
REMOTE=${REMOTE:-halcyon:halcyon-repo}
FORCE=${FORCE:-0}
VERIFY=${VERIFY:-1}
PURGE=${PURGE:-0}
CF_ZONE_ID=${CF_ZONE_ID:-}
CF_API_TOKEN=${CF_API_TOKEN:-}
CF_DOMAIN=${CF_DOMAIN:-https://repo.halcyon-linux.org}

# Resolve the public key next to the configured signing key unless overridden.
if [ -z "${PUBKEY:-}" ]; then
    keypath=$(
        python3 - <<'PY' 2>/dev/null || true
import configparser
c = configparser.ConfigParser()
c.read("etc/config.ini")
print(c.get("signing", "key", fallback=""))
PY
    )
    if [ -n "$keypath" ]; then
        case "$keypath" in
            /*)
                PUBKEY="${keypath}.pub"
                ;;
            */*)
                PUBKEY="$keypath.pub"
                ;;
            *)
                PUBKEY="etc/keys/${keypath}.pub"
                ;;
        esac
    else
        PUBKEY="/home/jmalcolm/.config/halcyon/halcyon-linux.rsa.pub"
    fi
fi

if [ ! -f "$PUBKEY" ]; then
    echo "error: signing public key not found: $PUBKEY" >&2
    exit 1
fi

tmpkeys=$(mktemp -d)
trap 'rm -rf "$tmpkeys"' EXIT
cp "$PUBKEY" "$tmpkeys/"

rclone_dry=()
if [ "$DRY_RUN" = 1 ]; then
    rclone_dry=(--dry-run)
fi

# Seed the local repository with the packages currently referenced by the
# remote index so reindexing does not drop already published packages.
sync_remote_packages() {
    local cat=$1 localdir=$2 remotedir=$3
    local tmpdir idx list
    tmpdir=$(mktemp -d)
    idx="$tmpdir/Packages.adb"
    if ! rclone copyto "$remotedir/Packages.adb" "$idx" 2>/dev/null; then
        rm -rf "$tmpdir"
        return 0
    fi

    if ! apk query --from=none --repository "$idx" --format=json \
        --fields=name,version '*' 2>/dev/null |
        python3 -c '
import json, sys
try:
    data = json.load(sys.stdin)
except Exception:
    raise SystemExit(1)
for e in data:
    print(e["name"] + "-" + e["version"] + ".apk")
' > "$tmpdir/all.list"; then
        rm -rf "$tmpdir"
        return 0
    fi

    list="$tmpdir/missing.list"
    : > "$list"
    while IFS= read -r f; do
        [ -e "$localdir/$f" ] || printf '%s\n' "$f" >> "$list"
    done < "$tmpdir/all.list"

    if [ -s "$list" ]; then
        echo "==> Syncing missing packages from $remotedir..."
        rclone copy --files-from "$list" "$remotedir" "$localdir"
    fi
    rm -rf "$tmpdir"
}

# Refuse to overwrite an existing .apk with different content; CDN caches
# package filenames as immutable for a year, so a rebuild must bump pkgrel.
check_package_conflicts() {
    local localdir=$1 remotedir=$2
    local local_hashes remote_hashes
    local_hashes=$(cd "$localdir" && md5sum -- *.apk 2>/dev/null || true)
    remote_hashes=$(rclone lsjson --hash --files-only "$remotedir" 2>/dev/null | python3 -c '
import json, sys
try:
    data = json.load(sys.stdin)
except Exception:
    data = []
for e in data:
    n = e.get("Name", "")
    if not n.endswith(".apk"):
        continue
    h = (e.get("Hashes") or {}).get("md5")
    if h:
        print(f"{h}  {n}")
' || true)

    [ -n "$remote_hashes" ] || return 0

    python3 - "$local_hashes" "$remote_hashes" <<'PY'
import sys
local = {}
for ln in sys.argv[1].splitlines():
    if not ln.strip():
        continue
    h, n = ln.split(None, 1)
    local[n.lstrip("*")] = h
bad = []
for ln in sys.argv[2].splitlines():
    if not ln.strip():
        continue
    h, n = ln.split(None, 1)
    if n in local and local[n] != h:
        bad.append((n, local[n], h))
if bad:
    for n, lh, rh in bad:
        print(
            f"error: refusing to overwrite existing package with different data: {n}\n"
            f"       local md5={lh} remote md5={rh}; bump pkgrel and rebuild",
            file=sys.stderr,
        )
    raise SystemExit(1)
PY
}

publish_category() {
    local cat=${1%/}
    local localrepo="packages/$cat"
    local localdir="$localrepo/$ARCH"
    local remotedir="$REMOTE/$cat/$ARCH"
    local idx="$localdir/Packages.adb"
    local cache_pkg="public, max-age=31536000, immutable"
    local cache_idx="no-store"

    if [ ! -d "$localdir" ]; then
        if [ "${SYNC_REMOTE:-1}" = 1 ]; then
            mkdir -p "$localdir"
        else
            echo "error: local repository not found: $localdir" >&2
            exit 1
        fi
    fi

    if [ "${SYNC_REMOTE:-1}" = 1 ]; then
        sync_remote_packages "$cat" "$localdir" "$remotedir"
    fi

    echo "==> Checking package files in $localdir against $remotedir..."
    check_package_conflicts "$localdir" "$remotedir"

    echo "==> Indexing $cat ($ARCH)..."
    ./cbuild index "$localrepo"

    if [ ! -f "$idx" ]; then
        echo "error: index not found: $idx" >&2
        exit 1
    fi

    if [ "$VERIFY" != 0 ]; then
        apk verify --keys-dir "$tmpkeys" "$idx" >/dev/null
        echo "==> Verified signed index: $idx"
    else
        echo "==> Skipping index verification (VERIFY=$VERIFY)"
    fi

    echo "==> Uploading packages to $remotedir..."
    local pkg_flags=(--include "*.apk")
    if [ "$FORCE" = 1 ]; then
        pkg_flags+=(--ignore-times)
    else
        pkg_flags+=(--ignore-existing)
    fi
    rclone copy "${rclone_dry[@]}" \
        --s3-no-check-bucket \
        --header-upload "Cache-Control: $cache_pkg" \
        "${pkg_flags[@]}" \
        "$localdir" "$remotedir"

    echo "==> Uploading index to $remotedir..."
    rclone copyto "${rclone_dry[@]}" \
        --s3-no-check-bucket \
        --ignore-times \
        --header-upload "Cache-Control: $cache_idx" \
        "$idx" "$remotedir/Packages.adb"
    if [ -f "$localdir/APKINDEX.tar.gz" ]; then
        rclone copyto "${rclone_dry[@]}" \
            --s3-no-check-bucket \
            --ignore-times \
            --header-upload "Cache-Control: $cache_idx" \
            "$localdir/APKINDEX.tar.gz" "$remotedir/APKINDEX.tar.gz"
    fi

    if [ "${DRY_RUN:-0}" = 0 ] && [ "$PURGE" = 1 ]; then
        if [ -n "$CF_ZONE_ID" ] && [ -n "$CF_API_TOKEN" ]; then
            echo "==> Purging index URLs via Cloudflare..."
            curl -fsS -X POST \
                "https://api.cloudflare.com/client/v4/zones/$CF_ZONE_ID/purge_cache" \
                -H "Authorization: Bearer $CF_API_TOKEN" \
                -H "Content-Type: application/json" \
                --data "{\"files\":[\"$CF_DOMAIN/$cat/$ARCH/Packages.adb\",\"$CF_DOMAIN/$cat/$ARCH/APKINDEX.tar.gz\"]}" \
                >/dev/null
        else
            echo "warning: PURGE=1 but CF_ZONE_ID/CF_API_TOKEN are not set; not purging" >&2
        fi
    fi
}

for cat in "$@"; do
    publish_category "$cat"
done

# Make the public key available at the bucket root for bootstrapping clients.
pubname=$(basename "$PUBKEY")
echo "==> Uploading public key as $REMOTE/$pubname..."
rclone copyto "${rclone_dry[@]}" \
    --s3-no-check-bucket \
    --header-upload "Cache-Control: public, max-age=300" \
    "$PUBKEY" "$REMOTE/$pubname"

echo "==> Done."
