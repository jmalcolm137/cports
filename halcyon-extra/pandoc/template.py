pkgname = "pandoc"
pkgver = "3.15"
pkgrel = 0
archs = ["x86_64"]
pkgdesc = "Universal markup converter"
license = "GPL-2.0-or-later"
url = "https://pandoc.org"
source = f"https://github.com/jgm/pandoc/releases/download/{pkgver}/pandoc-{pkgver}-linux-amd64.tar.gz"
sha256 = "b1b952cf00581713d9141f571b1855bc40fc766061ea97e51bba6f48efa0ddac"
# prebuilt static upstream binary
options = ["!check", "!debug", "!strip"]


def install(self):
    self.install_bin("bin/pandoc")
    self.install_link("usr/bin/pandoc-lua", "pandoc")
    self.install_link("usr/bin/pandoc-server", "pandoc")
    for page in ["pandoc.1.gz", "pandoc-lua.1.gz", "pandoc-server.1.gz"]:
        self.install_file(f"share/man/man1/{page}", "usr/share/man/man1")
