pkgname = "ab-av1"
pkgver = "0.12.0"
pkgrel = 0
build_style = "cargo"
hostmakedepends = ["cargo-auditable", "pkgconf"]
makedepends = ["rust-std"]
depends = ["ffmpeg"]
pkgdesc = "AV1 encoding with fast VMAF sampling"
license = "MIT"
url = "https://github.com/alexheretic/ab-av1"
source = f"{url}/archive/refs/tags/v{pkgver}.tar.gz"
sha256 = "2117ebd7091f6d22423bbfbf24bfffa53178babc24ae984174ae20014bd8bf7e"
# generates completions with the target binary
options = ["!cross"]


def post_build(self):
    from cbuild.util import cargo

    for shell in ["bash", "fish", "zsh"]:
        with open(self.cwd / f"ab-av1.{shell}", "w") as f:
            self.do(
                cargo.target_path(self, "ab-av1"),
                "print-completions",
                shell,
                stdout=f,
            )


def post_install(self):
    for shell in ["bash", "fish", "zsh"]:
        self.install_completion(f"ab-av1.{shell}", shell, "ab-av1")

    self.install_license("LICENSE")
