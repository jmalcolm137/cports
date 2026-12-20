pkgname = "supergif"
pkgver = "0.1.0"
pkgrel = 0
build_style = "cargo"
hostmakedepends = ["cargo-auditable"]
makedepends = ["rust-std"]
depends = ["ffmpeg", "python"]
pkgdesc = "GIF encoder with compression-guided color selection"
license = "custom:supergif"
url = "https://github.com/jordanful/supergif"
source = f"{url}/archive/refs/tags/v{pkgver}.tar.gz"
sha256 = "bc1d9de8a69b31f97901d06a9f41d9980dd1db04395f0eae4430a65d6c936bb0"
# upstream ships no license file
options = ["!distlicense"]


def install(self):
    from cbuild.util import cargo

    # the Python video front end invokes supergif-encoder from its own directory
    self.install_bin(cargo.target_path(self, "supergif"), name="supergif-encoder")
    self.install_file("supergif", "usr/bin", mode=0o755)
