pkgname = "ucblogo"
pkgver = "6.2.5"
pkgrel = 0
archs = ["x86_64"]
build_style = "gnu_configure"
configure_args = ["--enable-docs"]
make_dir = "."
hostmakedepends = [
    "autoconf",
    "automake",
    "texinfo",
    "texlive",
]
makedepends = ["wxwidgets-devel"]
pkgdesc = "Interpreter for the Logo programming language"
license = "GPL-3.0-or-later"
url = "https://github.com/jrincayc/ucblogo-code"
source = f"{url}/archive/refs/tags/version_{pkgver}.tar.gz"
sha256 = "668734c775d4f8eddb999094941572c55aaa1951b6936df2ba1f376427bedb3c"


def post_install(self):
    self.uninstall("usr/share/pixmaps")
