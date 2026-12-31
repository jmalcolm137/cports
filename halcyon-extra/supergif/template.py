pkgname = "supergif"
pkgver = "0.1.3"
pkgrel = 0
build_style = "cargo"
hostmakedepends = ["cargo-auditable"]
makedepends = ["rust-std"]
depends = ["ffmpeg", "python"]
pkgdesc = "GIF encoder with compression-guided color selection"
license = "custom:supergif"
url = "https://github.com/jordanful/supergif"
source = f"{url}/archive/refs/tags/v{pkgver}.tar.gz"
sha256 = "7725d12b838a1b258df76bfbbc86426c4f7ea34403c20b82ba9128ecf2e79301"
# upstream ships no license file
options = ["!distlicense"]


def install(self):
    from cbuild.util import cargo

    # the Python video front end invokes supergif-encoder from its own directory
    self.install_bin(cargo.target_path(self, "supergif"), name="supergif-encoder")
    self.install_file("supergif", "usr/bin", mode=0o755)
