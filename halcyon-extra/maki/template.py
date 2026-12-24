pkgname = "maki"
pkgver = "0.8.2"
pkgrel = 0
build_style = "cargo"
make_build_args = ["--locked", "-p", "maki"]
hostmakedepends = [
    "cargo-auditable",
    "cmake",
    "git",
    "pkgconf",
    "python",
]
makedepends = [
    "linux-headers",
    "rust-std",
    "zstd-devel",
]
depends = ["ca-certificates"]
pkgdesc = "Efficient AI coding agent with a native Rust TUI and Lua plugins"
license = "MIT"
url = "https://github.com/tontinton/maki"
source = f"{url}/archive/refs/tags/v{pkgver}.tar.gz"
sha256 = "adeee5b8ce4ef9f64fdc04285c05520d7a9e90a22257a9f8b78df2c886b25165"
env = {"MAKI_DISABLE_UPDATE": "1"}
# the test suite is large and intended to run with cargo-nextest
options = ["!check"]


def prepare(self):
    self.cargo.vendor(args=["--locked"])


def install(self):
    from cbuild.util import cargo

    self.install_bin(cargo.target_path(self, "maki"))
    self.install_license("LICENSE")
