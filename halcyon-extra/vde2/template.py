pkgname = "vde2"
pkgver = "2.3.3"
pkgrel = 0
build_style = "gnu_configure"
configure_args = [
    "--disable-static",
    "--disable-cryptcab",
]
configure_gen = ["autoreconf", "-fi"]
hostmakedepends = [
    "autoconf",
    "automake",
    "libtool",
    "pkgconf",
]
makedepends = [
    "libpcap-devel",
    "linux-headers",
]
pkgdesc = "Virtual Distributed Ethernet"
license = "GPL-2.0-or-later AND LGPL-2.1-or-later"
url = "https://github.com/virtualsquare/vde-2"
source = f"{url}/archive/refs/tags/v{pkgver}.tar.gz"
sha256 = "a7d2cc4c3d0c0ffe6aff7eb0029212f2b098313029126dcd12dc542723972379"
tool_flags = {"CFLAGS": ["-std=gnu17"]}
# no test suite
options = ["etcfiles", "!check"]


@split("libs")
def _(self):
    return self.default_libs()


@split("devel")
def _(self):
    return self.default_devel()
