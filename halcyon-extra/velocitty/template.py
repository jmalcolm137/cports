pkgname = "velocitty"
pkgver = "1.1.3"
pkgrel = 0
build_style = "meson"
hostmakedepends = [
    "desktop-file-utils",
    "gettext",
    "meson",
    "pkgconf",
    "python",
]
depends = [
    "graphene",
    "gtk4",
    "libadwaita",
    "python",
    "python-gobject",
    "python-setproctitle",
    "python-xapp",
    "vte-gtk4",
    "xapp",
    "xapp-symbolic-icons",
]
pkgdesc = "Terminal emulator for Linux desktops"
license = "GPL-3.0-or-later AND MIT"
url = "https://github.com/xapp-project/velocitty"
source = f"{url}/archive/refs/tags/{pkgver}.tar.gz"
sha256 = "509a0ab95a6c00537de5bc5df48ae25a2a35b2305910efbfd071a72878d0cc0b"
# upstream ships only a manual GUI test script
options = ["!check"]


def post_install(self):
    self.install_license("LICENSES/GPL-3.0-or-later.txt")
    self.install_license("LICENSES/MIT.txt")
