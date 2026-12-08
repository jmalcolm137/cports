pkgname = "cosmic-desktop"
pkgver = "1.12.0"
pkgrel = 0
archs = ["x86_64", "aarch64"]
prepare_after_patch = True
hostmakedepends = [
    "cargo-auditable",
    "clang-devel",
    "cmake",
    "findutils",
    "git",
    "gmake",
    "gsed",
    "just",
    "meson",
    "nasm",
    "ninja",
    "pkgconf",
    "python",
]
makedepends = [
    "alsa-lib-devel",
    "dav1d-devel",
    "dbus-devel",
    "elogind-devel",
    "flatpak-devel",
    "glib-devel",
    "gst-plugins-base-devel",
    "gstreamer-devel",
    "libdisplay-info-devel",
    "libdrm-devel",
    "libheif-devel",
    "libinput-devel",
    "libjpeg-turbo-devel",
    "libseat-devel",
    "libxcb-devel",
    "libxkbcommon-devel",
    "linux-pam-devel",
    "mesa-devel",
    "mesa-gbm-devel",
    "openssl3-devel",
    "pipewire-devel",
    "pixman-devel",
    "rust-std",
    "udev-devel",
    "wayland-devel",
    "wayland-protocols",
    "xcb-util-wm-devel",
]
depends = [
    "accountsservice",
    "adwaita-icon-theme",
    "bluez",
    "dav1d",
    "dbus",
    "dconf",
    "elogind",
    "flatpak",
    "fontconfig",
    "freetype",
    "glib",
    "gsettings-desktop-schemas",
    "gst-libav",
    "gst-plugins-base",
    "gst-plugins-good",
    "gvfs",
    "hicolor-icon-theme",
    "iso-codes",
    "libdisplay-info",
    "libdrm",
    "libglvnd",
    "libinput",
    "libseat-seatd",
    "libxkbcommon",
    "mesa-dri",
    "mesa-gbm-libs",
    "mesa-vulkan",
    "networkmanager",
    "pciutils",
    "pipewire",
    "pipewire-libs",
    "pixman",
    "polkit",
    "shared-mime-info",
    "udisks",
    "upower",
    "vulkan-loader",
    "wayland",
    "wireplumber",
    "xdg-desktop-portal",
    "xdg-desktop-portal-gtk",
    "xdg-user-dirs",
    "xdg-utils",
    "xwayland",
]
renames = ["cosmic"]
pkgdesc = "COSMIC desktop environment"
license = "GPL-3.0-only AND MPL-2.0 AND CC-BY-SA-4.0"
url = "https://github.com/pop-os/cosmic-epoch"
source = [
    "https://github.com/pop-os/cosmic-epoch/archive/refs/tags/epoch-1.12.0.tar.gz>cosmic-epoch-epoch-1.12.0.tar.gz",
    "https://github.com/pop-os/cosmic-session/archive/refs/tags/epoch-1.12.0.tar.gz>cosmic-session-epoch-1.12.0.tar.gz",
    "https://github.com/pop-os/cosmic-comp/archive/refs/tags/epoch-1.12.0.tar.gz>cosmic-comp-epoch-1.12.0.tar.gz",
    "https://github.com/pop-os/cosmic-panel/archive/refs/tags/epoch-1.12.0.tar.gz>cosmic-panel-epoch-1.12.0.tar.gz",
    "https://github.com/pop-os/cosmic-applets/archive/refs/tags/epoch-1.12.0.tar.gz>cosmic-applets-epoch-1.12.0.tar.gz",
    "https://github.com/pop-os/cosmic-applibrary/archive/refs/tags/epoch-1.12.0.tar.gz>cosmic-applibrary-epoch-1.12.0.tar.gz",
    "https://github.com/pop-os/cosmic-launcher/archive/refs/tags/epoch-1.12.0.tar.gz>cosmic-launcher-epoch-1.12.0.tar.gz",
    "https://github.com/pop-os/cosmic-settings/archive/refs/tags/epoch-1.12.0.tar.gz>cosmic-settings-epoch-1.12.0.tar.gz",
    "https://github.com/pop-os/cosmic-settings-daemon/archive/refs/tags/epoch-1.12.0.tar.gz>cosmic-settings-daemon-epoch-1.12.0.tar.gz",
    "https://github.com/pop-os/xdg-desktop-portal-cosmic/archive/refs/tags/epoch-1.12.0.tar.gz>xdg-desktop-portal-cosmic-epoch-1.12.0.tar.gz",
    "https://github.com/pop-os/cosmic-osd/archive/refs/tags/epoch-1.12.0.tar.gz>cosmic-osd-epoch-1.12.0.tar.gz",
    "https://github.com/pop-os/cosmic-bg/archive/refs/tags/epoch-1.12.0.tar.gz>cosmic-bg-epoch-1.12.0.tar.gz",
    "https://github.com/pop-os/cosmic-workspaces-epoch/archive/refs/tags/epoch-1.12.0.tar.gz>cosmic-workspaces-epoch-epoch-1.12.0.tar.gz",
    "https://github.com/pop-os/cosmic-notifications/archive/refs/tags/epoch-1.12.0.tar.gz>cosmic-notifications-epoch-1.12.0.tar.gz",
    "https://github.com/pop-os/cosmic-icons/archive/refs/tags/epoch-1.12.0.tar.gz>cosmic-icons-epoch-1.12.0.tar.gz",
    "https://github.com/pop-os/cosmic-greeter/archive/refs/tags/epoch-1.12.0.tar.gz>cosmic-greeter-epoch-1.12.0.tar.gz",
    "https://github.com/pop-os/cosmic-screenshot/archive/refs/tags/epoch-1.12.0.tar.gz>cosmic-screenshot-epoch-1.12.0.tar.gz",
    "https://github.com/pop-os/cosmic-edit/archive/refs/tags/epoch-1.12.0.tar.gz>cosmic-edit-epoch-1.12.0.tar.gz",
    "https://github.com/pop-os/cosmic-term/archive/refs/tags/epoch-1.12.0.tar.gz>cosmic-term-epoch-1.12.0.tar.gz",
    "https://github.com/pop-os/cosmic-randr/archive/refs/tags/epoch-1.12.0.tar.gz>cosmic-randr-epoch-1.12.0.tar.gz",
    "https://github.com/pop-os/cosmic-files/archive/refs/tags/epoch-1.12.0.tar.gz>cosmic-files-epoch-1.12.0.tar.gz",
    "https://github.com/pop-os/cosmic-store/archive/refs/tags/epoch-1.12.0.tar.gz>cosmic-store-epoch-1.12.0.tar.gz",
    "https://github.com/pop-os/cosmic-wallpapers/archive/refs/tags/epoch-1.12.0.tar.gz>cosmic-wallpapers-epoch-1.12.0.tar.gz",
    "https://github.com/pop-os/cosmic-idle/archive/refs/tags/epoch-1.12.0.tar.gz>cosmic-idle-epoch-1.12.0.tar.gz",
    "https://github.com/pop-os/cosmic-player/archive/refs/tags/epoch-1.12.0.tar.gz>cosmic-player-epoch-1.12.0.tar.gz",
    "https://github.com/pop-os/cosmic-initial-setup/archive/refs/tags/epoch-1.12.0.tar.gz>cosmic-initial-setup-epoch-1.12.0.tar.gz",
    "https://github.com/pop-os/launcher/archive/refs/tags/epoch-1.12.0.tar.gz>launcher-epoch-1.12.0.tar.gz",
    "https://github.com/pop-os/cosmic-monitor/archive/refs/tags/epoch-1.12.0.tar.gz>cosmic-monitor-epoch-1.12.0.tar.gz",
    "https://github.com/pop-os/cosmic-sound-theme/archive/refs/tags/epoch-1.12.0.tar.gz>cosmic-sound-theme-epoch-1.12.0.tar.gz",
    "https://github.com/pop-os/cosmic-osk/archive/refs/tags/epoch-1.12.0.tar.gz>cosmic-osk-epoch-1.12.0.tar.gz",
    "https://github.com/pop-os/cosmic-viewer/archive/refs/tags/epoch-1.12.0.tar.gz>cosmic-viewer-epoch-1.12.0.tar.gz",
]
source_paths = [
    ".",
    "+cosmic-session",
    "+cosmic-comp",
    "+cosmic-panel",
    "+cosmic-applets",
    "+cosmic-app-library",
    "+cosmic-launcher",
    "+cosmic-settings",
    "+cosmic-settings-daemon",
    "+xdg-desktop-portal-cosmic",
    "+cosmic-osd",
    "+cosmic-bg",
    "+cosmic-workspaces-epoch",
    "+cosmic-notifications",
    "+cosmic-icons",
    "+cosmic-greeter",
    "+cosmic-screenshot",
    "+cosmic-edit",
    "+cosmic-term",
    "+cosmic-randr",
    "+cosmic-files",
    "+cosmic-store",
    "+cosmic-wallpapers",
    "+cosmic-idle",
    "+cosmic-player",
    "+cosmic-initial-setup",
    "+pop-launcher",
    "+cosmic-monitor",
    "+cosmic-sound-theme",
    "+cosmic-osk",
    "+cosmic-viewer",
]
sha256 = [
    "11100d3e0c3725889abe0eb4447db83df74fb9bffce051bf2ceecbb869eee742",
    "b193591595716052a77c8b3620c31bc447725394ce4a78ebcd43ca630a51006e",
    "09a9521fdb3622e68063031ae9738a93db5193f52b238fdf7274090682b5d695",
    "31af1d7001e7b412cb5df70305da499547ebcd7f0d2d52906f9d9b790a72afc7",
    "4aeceb0da95c1a08fc4e84d5433e4d7899d07082e95faa7f2e8b32f46b025012",
    "effa9de263dd882ca02b5748a9ec852f53cf2ea34ae4bc97755b2a1fe85d57fc",
    "11f437c5c30181efa6289e9acbfad344fbd844d3803a6ec8bc13a42f7e32e74f",
    "801712c5394369d91a3386a3ff9473c5c96f5ac5a6a9eefaa79ac39fa11a9d65",
    "78307226db5e1c99e638cc2be104380ecfc6c27cf1fdaf325f92f3ea8e65dce7",
    "0d858c7e4402217b22c766df0d0df347015d5dbf0d6e1f5ad36e619db64cc5dd",
    "d4285833dad6bd7ce273b79a92c6af6d3920a6607a3f6e17dc51d7ca8ecadd52",
    "bd4e423c95671e2c8aaa26ad41d74146272dc6e5d73b6b520e1d98c6e1ff36f6",
    "853db058e4285ea85ca39d82a72a31d90fcc72de663ac1154db851b9cb2ccb19",
    "67d8d569a147bdc6e5e62056fdb075e63f27a1c091e16157bf05a63691ce84be",
    "0017b6eecac789496e59f9a4786f2d332ee1f040ba4a71a9116e4be0879f23c4",
    "516c69bac82cbd5747cf8676624313d83358e205d8099085216f7add7ab2d785",
    "096f72fd4c361e778d5e22118485883c84e1fe42af435ced4bfdc25f5ea2b7eb",
    "73a2dc3b63440a1ff326632b970236dadab59eefa79522a5d332d659e1d4900d",
    "7c06ccf7231056c3445d16fa6d3b5c4f9de59c1a06225dc2989b1065527ccae4",
    "ad235437a6e8813a581d4163a8461655208b2c47ff808a01241aa957f051f016",
    "14c8d674d4f2b4f15eb3f02b92cd45144feb02bd370ea168f9259fb4e3a137a7",
    "edacee33e7a0e9d111fc9d200048c044fbfe37676434e90c6330ef32ec967252",
    "3d871f1561ed9e1f2239c770a3aefb1c5399eaf2afcb6a7faf756c2f8cf3ea69",
    "894a3934d37f0041d33756af8fae73f0abad40b9174d40b2af13ead7ab916b64",
    "dce7745d3109ee911f2e802d592fc86f32065f66eb67c6e8791ec8e3878efae8",
    "1002f38c8c1f1e552e7fe14b02bac65709b66545c887b33aa8bb998e8c72860d",
    "2d3a8d31b374db5661062623bc86d64ea9b09d28aff65f8f4cd71f44dd74c941",
    "48341c2b17216b7dbd084cb3b09ad0665f60b65856548a9aff7755834500cd4d",
    "c221d30987048ffad06f5d1468c2b2290eb47f3be787556e5873ce0623085b65",
    "bca637910ecd77ede3a82c48ad6f9447ed17d179626daec6ebeec8d54e13a5e1",
    "e6c3f6f5682d96d20289f008fee2874ef6c348cc0f9add531eb44ea3fec92038",
]
# The epoch components default to systemd integration. Build the
# systemd-free variants and install dinit-compatible session helpers instead.
tool_flags = {"RUSTFLAGS": ["-Clink-arg=-fuse-ld=lld"]}
hardening = ["!int"]
# Checks are disabled because this is a multi-component meta build.
options = ["etcfiles", "!check", "!cross", "!debug", "!lto"]
# component justfiles use GNU xargs/sed extensions
exec_wrappers = [
    ("/usr/bin/gsed", "sed"),
    ("/usr/bin/gxargs", "xargs"),
]

_rust_components = [
    "cosmic-app-library",
    "cosmic-applets",
    "cosmic-bg",
    "cosmic-comp",
    "cosmic-edit",
    "cosmic-files",
    "cosmic-greeter",
    "cosmic-idle",
    "cosmic-initial-setup",
    "cosmic-launcher",
    "cosmic-monitor",
    "cosmic-notifications",
    "cosmic-osd",
    "cosmic-osk",
    "cosmic-panel",
    "cosmic-player",
    "cosmic-randr",
    "cosmic-screenshot",
    "cosmic-session",
    "cosmic-settings",
    "cosmic-settings-daemon",
    "cosmic-store",
    "cosmic-term",
    "cosmic-viewer",
    "cosmic-workspaces-epoch",
    "pop-launcher",
    "xdg-desktop-portal-cosmic",
]


def _cargo_env(self, offline=True):
    return {
        "CARGO_HOME": str(self.chroot_cwd / ".cargo-home"),
        "CARGO_TARGET_DIR": str(self.chroot_cwd / "target"),
        "CARGO_BUILD_JOBS": str(self.make_jobs),
        "CARGO_NET_OFFLINE": "true" if offline else "false",
        "VERGEN_GIT_COMMIT_DATE": "1970-01-01",
        "VERGEN_GIT_SHA": "unknown",
    }


def patch(self):
    from cbuild.util import patch

    patch.patch(
        self,
        sorted((self.template_path / "patches").glob("*.patch")),
        apply_args=["--recount", "-C1"],
    )


def prepare(self):
    env = _cargo_env(self, offline=False)
    for component in _rust_components:
        self.do(
            "cargo",
            "fetch",
            "--locked",
            wrksrc=component,
            env=env,
            allow_network=True,
        )


def build(self):
    self.do("just", "build", env=_cargo_env(self))
    self.do("meson", "setup", "build-sound", "cosmic-sound-theme")
    self.do("ninja", "-C", "build-sound")


def install(self):
    self.do(
        "just",
        "install",
        self.chroot_destdir,
        "/usr",
        env=_cargo_env(self),
    )
    self.do(
        "meson",
        "install",
        "-C",
        "build-sound",
        "--destdir",
        self.chroot_destdir,
    )

    # COSMIC installs systemd units and a systemd session target; dinit does
    # not consume them. Remove them and install the dinit service helper.
    self.uninstall("usr/lib/systemd", missing_ok=True)
    self.uninstall("usr/lib/sysusers.d/cosmic-greeter.conf", missing_ok=True)
    self.uninstall("usr/lib/tmpfiles.d/cosmic-greeter.conf", missing_ok=True)
    self.install_file(
        self.files_path / "cosmic-dinit-service", "usr/lib", mode=0o755
    )
    self.install_file(
        self.files_path / "50-cosmic-dinit.rules",
        "usr/share/polkit-1/rules.d",
        mode=0o644,
    )
    self.install_license("cosmic-session/LICENSE.md")
