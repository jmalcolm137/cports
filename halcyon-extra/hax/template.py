pkgname = "hax"
pkgver = "0.8.0"
pkgrel = 0
build_style = "meson"
hostmakedepends = ["meson", "pkgconf"]
makedepends = ["curl-devel", "jansson-devel"]
checkdepends = ["python", "tmux"]
depends = ["ca-certificates"]
pkgdesc = "Minimalist terminal-native coding agent"
license = "MIT"
url = "https://github.com/OleksandrChekhovskyi/hax"
source = f"{url}/archive/refs/tags/v{pkgver}.tar.gz"
sha256 = "3860c851df8ca6bf555c3ab3fb3fdd034e8c26b3ac2d5180142509c50ed173f2"
# upstream installs its internal static helper library alongside the binary
options = ["!lintstatic"]


def post_install(self):
    self.install_license("LICENSE")
