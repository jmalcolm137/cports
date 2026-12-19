pkgname = "antigravity-cli"
pkgver = "1.6.1"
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
            "b63aae5aca5037cb5f40513b24f4d9aa53e3eaaf3bdbf33a9abf6f9581f45b6a"
        )
    case "x86_64":
        sha256 = (
            "0e5b22d92b4b1198aa5d04c480c29af2e63c5b40a5db51ce23a854e5e6cf89d8"
        )
    case _:
        broken = f"not packaged for {self.profile.arch}"
# prebuilt statically linked binary, and upstream ships no license file
options = ["!strip", "!distlicense"]


def install(self):
    # upstream's installer installs the binary as agy
    self.install_bin("antigravity", name="agy")
