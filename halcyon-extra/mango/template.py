pkgname = "mango"
pkgver = "0.19.24"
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
sha256 = "9c6551186aaf90f6b3bec1f9ed504cb8c7f7ee71480a99c6ed68caa25b32c0d4"
options = ["etcfiles"]


def post_install(self):
    # Chimera and Halcyon use dinit, not systemd user services
    self.uninstall("usr/lib/systemd/user", missing_ok=True)
