pkgname = "gsoap"
pkgver = "2.8.149"
pkgrel = 0
build_style = "gnu_configure"
configure_args = [
    "--enable-ipv6",
    "--enable-c-locale",
    "--disable-static",
    "--disable-samples",
]
configure_gen = ["autoreconf", "-fi"]
hostmakedepends = [
    "autoconf",
    "automake",
    "bison",
    "flex",
    "libtool",
    "pkgconf",
]
makedepends = [
    "openssl4-devel",
    "zlib-ng-compat-devel",
]
pkgdesc = "C and C++ toolkit for SOAP/XML web services"
license = "GPL-2.0-only AND LicenseRef-gSOAP-1.3b"
url = "https://www.genivia.com/dev.html"
source = "https://prdownloads.sourceforge.net/gsoap2/gsoap_2.8.149.zip"
sha256 = "72ed7d98d0b61a8e64705115cbe4da26d1a2d5358cc65b68f7d9ca40fb88bf0f"
tool_flags = {
    "CFLAGS": ["-DWITH_MUSL"],
    "CXXFLAGS": ["-DWITH_MUSL"],
}
# upstream has no test suite
options = ["!check"]


def post_install(self):
    self.install_license("LICENSE.txt")
    self.install_license("GPLv2_license.txt")


@split("progs")
def _(self):
    return self.default_progs()


@split("devel")
def _(self):
    return self.default_devel()
