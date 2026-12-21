# Agent rules for the Halcyon cports tree

## M1: Halcyon musl always uses the latest stable mimalloc

The Halcyon libc is the `main/musl` template on the `halcyon` branch — the
musl the `halcyon-core`/`halcyon-extra` packages build and run against. It
must always use the latest **stable** mimalloc release, never an older one.

Before building, updating or refreshing musl:

1. Read `https://api.github.com/repos/microsoft/mimalloc/releases/latest` and
   take `tag_name` without the leading `v` (for example `v3.7.2` → `3.7.2`).
   Pre-releases are not stable and are not used.
2. Set `_mimalloc_ver` in `main/musl/template.py`, update the mimalloc
   `sha256` from
   `https://github.com/microsoft/mimalloc/archive/refs/tags/v<ver>.tar.gz`,
   and bump `pkgrel`.
3. Rebase the Halcyon libc integration on the new release:
   `patches/mimalloc-3-libc.patch`, `patches/0002-malloc-tls-aux.patch`,
   `files/mimalloc.c`, `files/mimalloc-verify-syms.sh`. Drop integration
   patches upstream made obsolete (the calloc errno patch is unnecessary from
   3.7 on). Do not fall back to a 2.x mimalloc.
4. Verify every `main/musl/patches/*.patch` applies to the musl snapshot and
   the mimalloc tarball, and that the integration compiles and passes the
   symbol check (`make MALLOC_DIR=external EXTRA_OBJ=…mimalloc.o`, which runs
   `mimalloc-verify-syms.sh`).

An upstream cports refresh must never leave musl on an older mimalloc. When
merging `upstream/master`, resolve `main/musl` in favour of the Halcyon
integration and rebase it onto upstream's current musl base. The 2026-12
refresh silently moved it from 3.6.1 to 2.5.5; it is now on 3.7.2.

## M2: Halcyon Linux bootstrap binaries

Halcyon packages must not rely on third-party prebuilt binaries. Prebuilt
binaries needed to bootstrap a package are captured from the latest successful
Halcyon package build into a `*-bootstrap` package in `halcyon-extra` (or
`halcyon-core` when appropriate):

1. The `*-bootstrap` package carries the Halcyon-built binary under a private
   `/usr/lib/<name>-bootstrap` prefix and a license file. It must not install
   conflicting public paths; it should depend on the standard Chimera Linux
   runtime packages it needs, and never on a GCC libstdc++ runtime package.
2. The bootstrap tarball is named
   `<name>-bootstrap-<pkgver>-<arch>-r<pkgrel>.tar.zst` (with a matching
   top-level directory containing `bin/`, `lib/` when needed, and the
   license). Host it
   under `https://repo.halcyon-linux.org/distfiles/`, which is the
   `distfiles/` prefix of the `halcyon:halcyon-repo` R2 bucket. Upload with
   `rclone copyto --s3-no-check-bucket --header-upload "Cache-Control:
   public, max-age=31536000, immutable" ...`, then update the `source` URL and
   `sha256` in the `*-bootstrap` template. As with `.apk` files, never replace
   an existing versioned tarball; bump the version instead.
3. The main package template must use the `*-bootstrap` package via
   `hostmakedepends` (for example `hostmakedepends = ["bun-bootstrap"]`) and
   must not download a third-party prebuilt binary. Add a
   `@custom_target("bootstrap", "build")` to the main template that writes
   `<name>-bootstrap-<pkgver>-<arch>-r<pkgrel>.tar.zst` for collection; run it with
   `./cbuild invoke-custom bootstrap <category>/<package>`.
4. After upgrading the package and successfully building and testing a new
   release, recapture its installed binary with the `bootstrap` custom target,
   upload the new tarball, bump `pkgver`/`pkgrel` and `sha256` in the
   `*-bootstrap` template (normally resetting `pkgrel` to 0 on a new version),
   and build/publish the updated bootstrap package before publishing the new
   release. Keep the `*-bootstrap` `update.py` ignored so automatic update
   checks do not track the upstream project independently of the main package.

### Bun

`halcyon-extra/bun-bootstrap` contains the captured Bun binary and its
private C++ ABI compatibility library under `/usr/lib/bun-bootstrap`; it is
the only place a prebuilt Bun binary is consumed, and it is published in
`halcyon-extra` so it is available to fresh systems (`apk add --virtual
bootstrap:cbuild bun-bootstrap`) and cports buildroots. The `halcyon-extra/bun`
template takes the binary from `bun-bootstrap`, adds its completions and
wrapper link, and must not contain a third-party Bun binary source URL.

Bun's C++ runtime must not require libstdc++ or GCC runtime packages to be
installed. Build and runtime dependencies are limited to the standard Chimera
Linux `llvm-clang`, `llvm-runtimes-devel`, and `llvm-runtimes` packages
(providing libc++abi); the private ABI shim is named `libbun_cxxabi.so.6` and
compiled against the system libc++abi.

## M3: Ladybird SDE builds must load live web pages

Every new Ladybird SDE build — CI, Flatpak releases, and the Halcyon
`ladybird-engine` packages (including the `x86-64-v1` baseline profile) — must
pass the live web smoke test before it is published. The test lives at
`scripts/test-web-smoke.py` in the `jmalcolm137/ladybird-sde` checkout and must
prove that the build can:

1. Load `https://en.wikipedia.org/wiki/Ladybird`.
2. Click a link on that Wikipedia page and successfully load the new page.
3. Load `https://news.ycombinator.com/` successfully.
4. Load `https://lwn.net/` successfully.

Run it against the built/installed engine, for example:

```sh
LADYBIRD_ENGINE_HOST=/usr/lib/sde/bin/ladybird-engine-host \
    scripts/test-web-smoke.py
```

Do not skip this test or publish a build that fails it. Any problem loading
those pages must be fixed immediately before publishing or handing the build
over for testing. The test is wired into the SDE CI, Flatpak release workflow,
and `scripts/test-browser-features.sh`; keep those hooks intact.
