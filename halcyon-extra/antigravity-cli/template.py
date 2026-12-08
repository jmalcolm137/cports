pkgname = "antigravity-cli"
pkgver = "1.5.26"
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
            "1b8338643aed0d5934cf5dafa431dde86840a7d69bcb8eba61482de05693734c"
        )
    case "x86_64":
        sha256 = (
            "a7bf7a613921d3b1b02618f161c2ee577fb450c4af52d35f4fc9048bbcc9b1c8"
        )
    case _:
        broken = f"not packaged for {self.profile.arch}"
# prebuilt statically linked binary, and upstream ships no license file
options = ["!strip", "!distlicense"]


def install(self):
    # upstream's installer installs the binary as agy
    self.install_bin("antigravity", name="agy")
