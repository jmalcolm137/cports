pkgname = "mango"
pkgver = "0.19.18"
pkgrel = 0
build_style = "meson"
hostmakedepends = [
    "meson",
    "pkgconf",
    "wayland-progs",
]
makedepends = [
    "cairo-devel",
    "cjson-devel",
    "glib-devel",
    "libdrm-devel",
    "libglvnd-devel",
    "libinput-devel",
    "libx11-devel",
    "libxcb-devel",
    "libxkbcommon-devel",
    "linux-headers",
    "pango-devel",
    "pcre2-devel",
    "pixman-devel",
    "scenefx-devel",
    "wayland-devel",
    "wayland-protocols",
    "wlroots0.20-devel",
    "xcb-util-wm-devel",
]
depends = ["xwayland"]
pkgdesc = "Wayland compositor based on wlroots and scenefx"
license = "GPL-3.0-or-later"
url = "https://github.com/mangowm/mango"
source = f"{url}/archive/refs/tags/{pkgver}.tar.gz"
sha256 = "7196c74601f2bcc41b8d0a4ce07293d7e5d83d4b0184c092d6b991ab5d343e48"
options = ["etcfiles"]


def post_install(self):
    # Chimera and Halcyon use dinit, not systemd user services
    self.uninstall("usr/lib/systemd/user", missing_ok=True)
