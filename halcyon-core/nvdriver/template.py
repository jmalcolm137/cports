pkgname = "nvdriver"
pkgver = "0.4.0"
pkgrel = 3
archs = ["x86_64"]
makedepends = ["dinit-chimera"]
depends = ["bash", "kmod", "udev", "util-linux-mount"]
pkgdesc = "Open-source clean-room NVIDIA GPU kernel driver"
license = "MIT"
url = "https://github.com/nvdriver/nvdriver"
source = f"{url}/archive/refs/tags/v{pkgver}.tar.gz"
sha256 = "86a8eb23997f0de09a1f4cd0b827e2b99b6cfb7d5b6936030f6213e6768c72ac"
# no test suite; the kernel build step performs its own module checks
options = ["!check"]


def install(self):
    self.install_license("LICENSE")
    self.install_file(
        "NOTICE.txt", f"usr/share/licenses/{pkgname}", mode=0o644
    )
    self.install_files("licenses", f"usr/share/licenses/{pkgname}")

    self.install_file(
        "tools/bind_dev_nodes.sh",
        "usr/lib/nvdriver",
        name="bind-dev-nodes",
        mode=0o755,
    )
    self.install_file(
        self.files_path / "nvdriver-devnodes-start",
        "usr/lib/nvdriver",
        mode=0o755,
    )
    self.install_service(self.files_path / "nvdriver-devnodes", enable=True)
    self.install_file(
        self.files_path / "70-nvdriver.rules",
        "usr/lib/udev/rules.d",
    )
    self.install_file(
        self.files_path / "nvdriver-modprobe.conf",
        "usr/lib/modprobe.d",
        name="nvdriver.conf",
    )
    self.install_file(
        self.files_path / "nvdriver-modules-load.conf",
        "usr/lib/modules-load.d",
        name="nvdriver.conf",
    )
    self.install_initramfs(
        self.files_path / "nvdriver-initramfs-hook", name="nvdriver"
    )

    srcp = f"usr/src/nvdriver-{pkgver}"
    for f in [
        "Makefile",
        "utils.mk",
        "version.mk",
        "rust-toolchain.toml",
        "LICENSE",
        "NOTICE.txt",
    ]:
        self.install_file(f, srcp)
    for d in ["src", "kernel-open", "tools", "licenses"]:
        self.install_files(d, srcp)
    self.install_file(
        self.files_path / "ckms.ini", srcp, template={"VERSION": pkgver}
    )


@split("nvdriver-ckms")
def _(self):
    self.subdesc = "kernel module sources"
    self.install_if = [self.parent, "ckms"]
    self.depends = [
        self.parent,
        "ckms",
        "gmake",
        "llvm-clang",
        "llvm-lld",
        "python",
        "rust",
        "rust-std-bare",
    ]

    return ["usr/src"]
