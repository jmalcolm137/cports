pkgname = "python-ifaddr"
pkgver = "0.2.0"
pkgrel = 0
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-setuptools",
]
depends = ["python"]
pkgdesc = "Cross-platform network interface and IP address enumeration library"
license = "MIT"
url = "https://github.com/pydron/ifaddr"
source = f"$(PYPI_SITE)/i/ifaddr/ifaddr-{pkgver}.tar.gz"
sha256 = "cc0cbfcaabf765d44595825fb96a99bb12c79716b73b44330ea38ee2b0c4aed4"
# tests rely on live host network interfaces
options = ["!check"]


def post_install(self):
    self.install_license("LICENSE.txt")
