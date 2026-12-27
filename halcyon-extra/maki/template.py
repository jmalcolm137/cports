pkgname = "maki"
pkgver = "0.8.3"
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
sha256 = "18520424ecab001ae64e5adc301f76da20561f800b47146d88fffc726537d546"
env = {"MAKI_DISABLE_UPDATE": "1"}
# the test suite is large and intended to run with cargo-nextest
options = ["!check"]


def prepare(self):
    self.cargo.vendor(args=["--locked"])


def install(self):
    from cbuild.util import cargo

    self.install_bin(cargo.target_path(self, "maki"))
    self.install_license("LICENSE")
