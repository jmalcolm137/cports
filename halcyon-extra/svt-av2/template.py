pkgname = "svt-av2"
pkgver = "0.1_rc2"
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
# v0.1-rc2 is not tagged upstream yet; pin the version commit snapshot
_commit = "498b20ac7809e385b34a12ca05b6b2aca866083b"
source = f"{url}/archive/{_commit}.tar.gz"
sha256 = "1b3af8d30abdbaf6d396474437181caa96399b550c57d045c8aba9e19dcc55a7"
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
