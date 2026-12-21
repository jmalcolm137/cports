pkgname = "superlight"
pkgver = "1.0.11"
pkgrel = 1
build_style = "meson"
hostmakedepends = [
    "desktop-file-utils",
    "gettext",
    "meson",
    "pkgconf",
    "python",
]
depends = [
    "gtk+3",
    "python",
    "python-cairo",
    "python-gobject",
    "python-setproctitle",
    "python-xapp",
    "upower",
    "xapp",
    "xapp-symbolic-icons",
]
pkgdesc = "System monitor for Linux desktops"
license = "GPL-3.0-or-later"
url = "https://github.com/xapp-project/superlight"
source = f"{url}/archive/refs/tags/{pkgver}.tar.gz"
sha256 = "7936d2c27d0b102b3cc4864972aef1db4883b2e25f9c97d4c30052a9c9f3103f"
# upstream ships only a manual test script requiring root and a running GUI session
options = ["!check"]
