pkgname = "hax"
pkgver = "0.7.0"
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
sha256 = "46c40ee15ab7ce6e6ff08d3b0e61ac858cf7b0af91c9167d5e79897e7bc92d2e"


def post_install(self):
    self.install_license("LICENSE")
