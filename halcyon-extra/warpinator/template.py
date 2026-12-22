pkgname = "warpinator"
pkgver = "2.0.10"
pkgrel = 0
build_style = "meson"
hostmakedepends = [
    "desktop-file-utils",
    "gettext",
    "meson",
    "pkgconf",
    "python",
    "python-setuptools",
]
makedepends = ["linux-headers", "llvm-runtimes-devel-static", "python-devel"]
depends = [
    "bubblewrap",
    "gtk+3",
    "polkit",
    "python",
    "python-cairo",
    "python-cryptography",
    "python-gobject",
    "python-ifaddr",
    "python-netifaces",
    "python-pynacl",
    "python-qrcode",
    "python-setproctitle",
    "python-xapp",
    "xapp",
    "xapp-symbolic-icons",
]
pkgdesc = "Share files across the LAN"
license = "GPL-3.0-or-later"
url = "https://github.com/linuxmint/warpinator"
source = f"{url}/archive/refs/tags/{pkgver}.tar.gz"
sha256 = "dbc15ff6528d2dda31a446f8583ec7eff866932a289e1d87fb3a7cc747d7ca97"
hardening = ["!int"]
# upstream has only a manual GUI/integration test script
options = ["etcfiles", "!check", "!lto"]
