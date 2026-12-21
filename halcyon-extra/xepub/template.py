pkgname = "xepub"
pkgver = "1.0.9"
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
    "libsoup",
    "python",
    "python-gobject",
    "python-setproctitle",
    "python-xapp",
    "webkitgtk",
    "xapp",
    "xapp-symbolic-icons",
]
pkgdesc = "EPUB reader for Linux desktops"
license = "GPL-3.0-or-later"
url = "https://github.com/xapp-project/xepub"
source = f"{url}/archive/refs/tags/{pkgver}.tar.gz"
sha256 = "3b8f03233c2caf9aee4abf06e4b97b2e8d9fcb89b2dd36b7c10565f2fdbe9a9e"
