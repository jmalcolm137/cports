pkgname = "python-xapp"
pkgver = "3.0.7"
pkgrel = 0
build_style = "meson"
hostmakedepends = [
    "gettext",
    "meson",
    "pkgconf",
    "python",
]
depends = [
    "gtk+3",
    "pango",
    "python",
    "python-gobject",
    "python-psutil",
    "xapp",
]
pkgdesc = "Python 3 XApp library"
license = "LGPL-2.0-or-later"
url = "https://github.com/linuxmint/python3-xapp"
source = f"{url}/archive/refs/tags/{pkgver}.tar.gz"
sha256 = "d385bcc504bb974be3aa63de4518d7e91d6a9eacc9cb6eb2eccf2cb95bc80446"
# upstream only ships a manual GUI dialog test
options = ["!check"]
