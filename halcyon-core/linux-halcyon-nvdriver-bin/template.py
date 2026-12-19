pkgname = "linux-halcyon-nvdriver-bin"
pkgver = "0.4.0.7.3.9"
_nvdriverver = ".".join(pkgver.split(".")[0:3])
_kernver = pkgver[len(_nvdriverver) + 1 :]
pkgrel = 0
archs = ["x86_64"]
hostmakedepends = ["perl", "python", "ckms"]
makedepends = ["linux-halcyon-devel", "nvdriver-ckms"]
# provides the same thing as the ckms variant
depends = [f"linux-halcyon~{_kernver}", f"nvdriver~{_nvdriverver}"]
pkgdesc = f"Nvdriver modules for linux-halcyon {_kernver}"
license = "MIT"
url = "https://github.com/nvdriver/nvdriver"
options = ["!cross"]


def init_configure(self):
    from cbuild.util import linux

    self._linux_version = linux.get_version(self, _kernver)


def configure(self):
    from cbuild.util import linux

    linux.ckms_configure(self, "nvdriver", _nvdriverver, self._linux_version)


def build(self):
    from cbuild.util import linux

    linux.ckms_build(self, "nvdriver", _nvdriverver, self._linux_version)


def install(self):
    from cbuild.util import linux

    linux.ckms_install(self, "nvdriver", _nvdriverver, self._linux_version)

    srcp = linux.get_modsrc(self, "nvdriver", _nvdriverver)
    self.install_license(srcp / "LICENSE")
