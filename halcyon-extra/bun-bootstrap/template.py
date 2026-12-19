pkgname = "bun-bootstrap"
pkgver = "1.5.0"
pkgrel = 1
archs = ["x86_64"]
depends = ["llvm-runtimes"]
pkgdesc = "Bootstrap binary of the Bun JavaScript runtime"
license = "MIT AND LGPL-2.0-or-later"
url = "https://bun.sh"
source = f"https://repo.halcyon-linux.org/distfiles/bun-bootstrap-{pkgver}-{self.profile.arch}-r{pkgrel}.tar.zst"
sha256 = ["c438d1135ab4f5608c4a89f6b2aa462d74fb4d879c2966f6717904243ec0fe71"]
# The captured binary is prebuilt and uses a private C++ ABI shim alongside
# the system libc++abi runtime; dependencies are declared explicitly.
options = [
    "!check",
    "!cross",
    "!debug",
    "!lto",
    "!scanrundeps",
    "!scanshlibs",
    "!strip",
]


def install(self):
    self.install_files("bin", "usr/lib/bun-bootstrap")
    self.install_files("lib", "usr/lib/bun-bootstrap")
    self.install_license("LICENSE.md")
