pkgname = "bun"
pkgver = "1.5.0"
pkgrel = 0
archs = ["x86_64"]
hostmakedepends = ["bun-bootstrap", "llvm-clang"]
makedepends = ["llvm-runtimes-devel"]
depends = ["ca-certificates", "llvm-runtimes"]
pkgdesc = "Fast JavaScript runtime, bundler, test runner and package manager"
license = "MIT AND LGPL-2.0-or-later"
url = "https://bun.sh"
# The binary built by the latest successful release is captured into
# bun-bootstrap and used instead of downloading an upstream release binary.
# The ABI shim is intentionally kept outside the scan paths; dependencies are
# declared explicitly.
options = [
    "!check",
    "!cross",
    "!debug",
    "!lto",
    "!scanrundeps",
    "!scanshlibs",
    "!strip",
]


def build(self):
    self.do("cp", "/usr/lib/bun-bootstrap/bin/bun", "bun")
    self.do("cp", "/usr/lib/bun-bootstrap/lib/libbun_cxxabi.so.6", ".")

    # Bun's musl binary imports a small subset of the C++ runtime ABI.
    # Provide a self-contained shim built with the system clang and
    # libc++abi packages.
    self.cp(self.files_path / "cxx_abi_compat.c", ".")
    self.do(
        "clang",
        "-shared",
        "-fPIC",
        "-O2",
        "-Wl,-soname,libbun_cxxabi.so.6",
        "-o",
        "libbun_cxxabi.so.6",
        "cxx_abi_compat.c",
        "-Wl,--no-as-needed",
        "-lc++abi",
    )

    for shell in ["bash", "fish", "zsh"]:
        self.do(
            "sh",
            "-c",
            f"SHELL=/bin/{shell} LD_LIBRARY_PATH=. ./bun completions {shell} > bun.{shell}",
        )


def install(self):
    self.install_bin("bun")
    self.install_link("usr/bin/bunx", "bun")

    self.install_dir("usr/lib/bun")
    self.install_file("libbun_cxxabi.so.6", "usr/lib/bun", mode=0o755)

    self.install_file(
        "bun.bash", "usr/share/bash-completion/completions", name="bun"
    )
    self.install_file(
        "bun.fish", "usr/share/fish/vendor_completions.d", name="bun.fish"
    )
    self.install_file("bun.zsh", "usr/share/zsh/site-functions", name="_bun")

    self.install_license(self.files_path / "LICENSE.md")


@custom_target("bootstrap", "build")
def _(self):
    bdirn = f"bun-bootstrap-{pkgver}-{self.profile.arch}"
    self.mkdir(f"{bdirn}/bin", parents=True)
    self.mkdir(f"{bdirn}/lib")
    self.cp("bun", f"{bdirn}/bin/bun")
    self.cp("libbun_cxxabi.so.6", f"{bdirn}/lib/libbun_cxxabi.so.6")
    self.cp(self.files_path / "LICENSE.md", f"{bdirn}/LICENSE.md")
    outn = f"{bdirn}-r{pkgrel}.tar.zst"
    self.do(
        "tar",
        "cvf",
        outn,
        "--zstd",
        "--options",
        f"zstd:compression-level=19,zstd:threads={self.make_jobs}",
        bdirn,
    )
    self.rm(bdirn, recursive=True)
    self.log_green(
        f"SUCCESS: build done, upload {outn} to "
        "halcyon:halcyon-repo/distfiles and update bun-bootstrap"
    )
