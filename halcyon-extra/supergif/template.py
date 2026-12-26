pkgname = "supergif"
pkgver = "0.1.2"
pkgrel = 0
build_style = "cargo"
hostmakedepends = ["cargo-auditable"]
makedepends = ["rust-std"]
depends = ["ffmpeg", "python"]
pkgdesc = "GIF encoder with compression-guided color selection"
license = "custom:supergif"
url = "https://github.com/jordanful/supergif"
source = f"{url}/archive/refs/tags/v{pkgver}.tar.gz"
sha256 = "a1e4f71e32fc871488d3f88c3caf1831e507ca8b7401a10b1953020f0c80a433"
# upstream ships no license file
options = ["!distlicense"]


def install(self):
    from cbuild.util import cargo

    # the Python video front end invokes supergif-encoder from its own directory
    self.install_bin(cargo.target_path(self, "supergif"), name="supergif-encoder")
    self.install_file("supergif", "usr/bin", mode=0o755)
