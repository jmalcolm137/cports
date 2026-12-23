pkgname = "supergif"
pkgver = "0.1.1"
pkgrel = 0
build_style = "cargo"
hostmakedepends = ["cargo-auditable"]
makedepends = ["rust-std"]
depends = ["ffmpeg", "python"]
pkgdesc = "GIF encoder with compression-guided color selection"
license = "custom:supergif"
url = "https://github.com/jordanful/supergif"
source = f"{url}/archive/refs/tags/v{pkgver}.tar.gz"
sha256 = "78493fc3a2bbcbc3e55e97fae0285e6bb73f304e10f553b60429db52f08fa1e9"
# upstream ships no license file
options = ["!distlicense"]


def install(self):
    from cbuild.util import cargo

    # the Python video front end invokes supergif-encoder from its own directory
    self.install_bin(cargo.target_path(self, "supergif"), name="supergif-encoder")
    self.install_file("supergif", "usr/bin", mode=0o755)
