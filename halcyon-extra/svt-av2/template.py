pkgname = "svt-av2"
pkgver = "0.1"
pkgrel = 0
build_style = "cmake"
configure_args = [
    "-DCMAKE_BUILD_TYPE=Release",
    "-DBUILD_APPS=ON",
    "-DBUILD_SHARED_LIBS=ON",
    "-DBUILD_TESTING=OFF",
    "-DSVT_AV2_LTO=OFF",
]
hostmakedepends = [
    "cmake",
    "nasm",
    "ninja",
    "pkgconf",
]
pkgdesc = "AOMedia Scalable Video Technology AV2 encoder and library"
license = "BSD-3-Clause-Clear"
url = "https://github.com/AOMediaCodec/SVT-AV2"
source = f"{url}/archive/refs/tags/v{pkgver}.tar.gz"
sha256 = "e6cc6e7a0e750e22bbb971f4065824a81f290ab3340714bd9d4a7b3edc07293d"
# upstream documents integer/UB issues on encode paths
hardening = ["vis", "cfi", "!int"]
# tests need downloaded AV2 test vectors and some upstream API tests are disabled in CI
options = ["!check"]


def post_install(self):
    self.install_license("LICENSE.md")


@split("devel")
def _(self):
    return self.default_devel()


@split("libs")
def _(self):
    return self.default_libs()
