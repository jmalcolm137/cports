pkgname = "antigravity-cli"
pkgver = "1.6.0"
pkgrel = 0
archs = ["x86_64", "aarch64"]
# upstream ships glibc and musl builds; Chimera uses musl
_arch = {"x86_64": "x64", "aarch64": "arm64"}.get(self.profile.arch)
pkgdesc = "Google Antigravity CLI"
license = "custom:antigravity-cli"
url = "https://github.com/google-antigravity/antigravity-cli"
source = f"{url}/releases/download/{pkgver}/agy_cli_linux_{_arch}_musl.tar.gz"
match self.profile.arch:
    case "aarch64":
        sha256 = (
            "93e8f02faf9439705e0c347db66d9a6cdef6649596e4f1797ddc3360f48fe863"
        )
    case "x86_64":
        sha256 = (
            "891278f1bce9c0bf1940b2bb1710f73905c80ebee1b40304139ff0e81ae5874a"
        )
    case _:
        broken = f"not packaged for {self.profile.arch}"
# prebuilt statically linked binary, and upstream ships no license file
options = ["!strip", "!distlicense"]


def install(self):
    # upstream's installer installs the binary as agy
    self.install_bin("antigravity", name="agy")
