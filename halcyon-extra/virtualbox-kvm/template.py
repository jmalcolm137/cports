pkgname = "virtualbox-kvm"
pkgver = "20261021"
pkgrel = 2
_vboxver = "7.2.22"
_kbuild_commit = "796fb76dfbe4f806d37d30ac0ac1a05ef9f425ff"
_kstuff_commit = "bfd84ef3a2434db5aabbed45a38d6049141997e1"
archs = ["x86_64"]
hostmakedepends = [
    "acpica",
    "autoconf",
    "automake",
    "bash",
    "binutils",
    "bison",
    "cdrkit",
    "curl",
    "findutils",
    "flex",
    "gettext-devel",
    "git",
    "glslang-progs",
    "gmake",
    "gperf",
    "gsoap-progs",
    "gtar",
    "help2man",
    "libtool",
    "libxml2-progs",
    "libxslt-progs",
    "nasm",
    "perl",
    "pkgconf",
    "python",
    "python-setuptools",
    "qt6-qttools",
    "texinfo",
    "unzip",
    "zip",
]
makedepends = [
    "alsa-lib-devel",
    "curl-devel",
    "dbus-devel",
    "glslang-devel",
    "glu-devel",
    "gsoap-devel",
    "libcap-devel",
    "libpng-devel",
    "libpulse-devel",
    "libtpms-devel",
    "libvncserver-devel",
    "libvpx-devel",
    "libx11-devel",
    "libxcomposite-devel",
    "libxcursor-devel",
    "libxext-devel",
    "libxinerama-devel",
    "libxml2-devel",
    "libxmu-devel",
    "libxrandr-devel",
    "libxslt-devel",
    "libxt-devel",
    "libxtst-devel",
    "linux-headers",
    "linux-pam-devel",
    "lvm2-devel",
    "mesa-devel",
    "openssl4-devel",
    "python-devel",
    "qt6-qtbase-devel",
    "qt6-qtscxml-devel",
    "qt6-qttools-devel",
    "sdl1.2_ttf-devel",
    "sdl12-compat-devel",
    "vde2-devel",
    "xorgproto",
    "xz-devel",
    "zlib-ng-compat-devel",
]
depends = [
    "alsa-lib",
    "curl",
    "gsoap",
    "libpulse",
    "libxfixes",
    "linux-pam-libs",
    "lvm2-dm",
    "procps",
    "python",
    "shared-mime-info",
    "vde2-libs",
    "vulkan-loader",
]
pkgdesc = "Powerful x86 virtualization with KVM backend"
license = "GPL-3.0-only AND (GPL-3.0-only OR CDDL-1.0)"
url = "https://github.com/cyberus-technology/virtualbox-kvm"
source = [
    f"https://download.virtualbox.org/virtualbox/{_vboxver}/VirtualBox-{_vboxver}.tar.bz2",
    f"{url}/releases/download/dev-{pkgver}/kvm-backend-{_vboxver}-dev-{pkgver}.patch",
    f"https://github.com/VirtualBox/kbuild/archive/{_kbuild_commit}.tar.gz",
    f"https://github.com/axbannaz/kstuff-mirror/archive/{_kstuff_commit}.tar.gz",
]
source_paths = [".", "kvm-backend", "kbuild", "kbuild/src/lib/kStuff"]
sha256 = [
    "440a2b3eeb46e7e992961b70ef24f43e95b3c99fa2ab30aac20b963ef9e91ad7",
    "96956ccc1374d542adee6047b8e43b37fe07472be6637fd3258ad6f218621456",
    "ea9c7bf88f4e87176ced0e531d4c308601eb745b8b372777d9ace31d27b585df",
    "bb148c2612206db2f7f236d78e4d10eb572ddb7f16651dd3b5e6997be79527ba",
]
file_modes = {
    "usr/lib/virtualbox/VBoxNetAdpCtl": ("root", "root", 0o4511),
    "usr/lib/virtualbox/VBoxVolInfo": ("root", "root", 0o4511),
}
# FIXME: many warnings/UB in VirtualBox; tests require a running VM/GUI
hardening = ["!int", "!vis", "!cfi"]
# tests need a running VM and network; cross builds are not supported
# Manual smoke tests required before publishing a new build on a KVM host:
#   VBoxManage --version
#   VBoxHeadless --version
#   VBoxBugReport --help
#   VBoxManage list systemproperties
#   VBoxManage list hostinfo
#   VBoxManage createvm --name testvm --ostype Other --register
#   VBoxManage showvminfo testvm
#   VBoxManage unregistervm testvm --delete
# Also verify the packaged ELF binaries do not need libstdc++ or libgcc_s.
options = ["!check", "!cross", "!debug", "!lto", "etcfiles"]


def patch(self):
    from cbuild.util import patch

    kvm_patch = self.cwd / (
        f"kvm-backend/kvm-backend-{_vboxver}-dev-{pkgver}.patch"
    )
    patch.patch(self, [kvm_patch, *sorted(self.patches_path.glob("*.patch"))])


def configure(self):
    kbuild = self.chroot_cwd / "kbuild"
    self.cp(self.files_path / "LocalConfig.kmk", "LocalConfig.kmk")
    (self.cwd / "kbuild/SvnInfo.kmk").write_text(
        "KBUILD_SVN_REV := 3685\n"
        "KBUILD_SVN_URL := https://github.com/VirtualBox/kbuild\n"
    )
    # The tarballs ship glibc-linked kBuild binaries for several hosts. Build
    # kBuild from source so the build uses a native musl toolchain.
    for stale in ("linux.amd64", "linux.x86"):
        stale_dir = self.cwd / "kbuild/kBuild/bin" / stale
        if stale_dir.is_dir():
            self.rm(f"kbuild/kBuild/bin/{stale}", recursive=True)

    self.do(
        "gmake",
        "-f",
        "bootstrap.gmk",
        wrksrc="kbuild",
        env={
            "KBUILD_TARGET": "linux",
            "KBUILD_TARGET_ARCH": "amd64",
            "KBUILD_TARGET_CPU": "blend",
            "KBUILD_HOST": "linux",
            "KBUILD_HOST_ARCH": "amd64",
            "KBUILD_HOST_CPU": "blend",
            "KBUILD_TYPE": "release",
            "KBUILD_PATH": str(kbuild / "kBuild"),
        },
    )

    self.do(
        "./configure",
        "--with-kvm",
        "--disable-docs",
        "--disable-kmods",
        "--disable-vmmraw",
        "--disable-hardening",
        "--disable-java",
        "--enable-vde",
        "--enable-vnc",
        "--enable-webservice",
        "--with-makeself=/usr/bin/echo",
        "--with-nasm=/usr/bin/nasm",
        f"--with-gcc={self.get_tool('CC')}",
        f"--with-g++={self.get_tool('CXX')}",
        f"--with-kbuild={kbuild / 'kBuild'}",
    )


def build(self):
    self.do(
        "bash",
        "-c",
        f". ./env.sh && kmk -j{self.make_jobs}",
    )
    self.do(
        "bash",
        "-c",
        ". ./env.sh && kmk -C src/VBox/ExtPacks/VNC packing",
    )


def install(self):
    out = "out/linux.amd64/release/bin"

    self.install_dir("usr/lib/virtualbox")

    # libraries and non-PATH executables
    self.install_file(f"{out}/*.so", "usr/lib/virtualbox", mode=0o755, glob=True)
    self.install_file(f"{out}/*.r0", "usr/lib/virtualbox", mode=0o644, glob=True)
    self.install_file(
        f"{out}/VBoxEFI*.fd", "usr/lib/virtualbox", mode=0o644, glob=True
    )

    for name in (
        "VirtualBoxVM",
        "VBoxHeadless",
        "VBoxNetAdpCtl",
        "VBoxNetDHCP",
        "VBoxNetNAT",
        "VBoxSDL",
        "VirtualBox",
        "VBoxManage",
        "VBoxSVC",
        "VBoxExtPackHelperApp",
        "VBoxAutostart",
        "VBoxBalloonCtrl",
        "VBoxBugReport",
        "VBoxVolInfo",
        "vbox-img",
        "vboximg-mount",
        "vboxwebsrv",
        "webtest",
    ):
        self.install_file(f"{out}/{name}", "usr/lib/virtualbox", mode=0o755)

    self.install_file(f"{out}/VBox.sh", "usr/bin", name="VBox", mode=0o755)
    for name in (
        "VirtualBox",
        "VirtualBoxVM",
        "VBoxManage",
        "VBoxSDL",
        "VBoxHeadless",
        "VBoxBugReport",
        "VBoxBalloonCtrl",
        "VBoxAutostart",
        "vboxwebsrv",
    ):
        self.install_link(f"usr/bin/{name}", "VBox")
        if name.lower() != name:
            self.install_link(f"usr/bin/{name.lower()}", "VBox")
    for name in ("vbox-img", "vboximg-mount"):
        self.install_link(f"usr/bin/{name}", f"../lib/virtualbox/{name}")

    self.install_files(f"{out}/components", "usr/lib/virtualbox")
    self.install_files(f"{out}/UnattendedTemplates", "usr/lib/virtualbox")
    self.install_dir("usr/lib/virtualbox/ExtensionPacks")
    if (self.cwd / out / "ExtensionPacks/VNC").is_dir():
        self.install_files(
            f"{out}/ExtensionPacks/VNC",
            "usr/lib/virtualbox/ExtensionPacks",
        )
    self.install_file(
        f"{out}/nls/*.qm", "usr/lib/virtualbox/nls", mode=0o644, glob=True
    )
    for name in ("VBoxCreateUSBNode.sh", "VBoxSysInfo.sh"):
        self.install_file(f"{out}/{name}", "usr/share/virtualbox", mode=0o755)
    icons = self.cwd / out / "icons"
    if icons.is_dir():
        for size_dir in sorted(icons.iterdir()):
            if not size_dir.is_dir():
                continue
            for f in sorted(size_dir.iterdir()):
                if f.is_file():
                    context = (
                        "apps" if f.stem == "virtualbox" else "mimetypes"
                    )
                    self.install_file(
                        f"{out}/icons/{size_dir.name}/{f.name}",
                        f"usr/share/icons/hicolor/{size_dir.name}/{context}",
                        mode=0o644,
                    )

    self.install_file(
        f"{out}/virtualbox.desktop",
        "usr/share/applications",
        mode=0o644,
    )
    self.install_file(
        f"{out}/virtualbox.xml",
        "usr/share/mime/packages",
        mode=0o644,
    )
    self.install_dir("etc/vbox")
    (self.destdir / "etc/vbox/vbox.cfg").write_text(
        "INSTALL_DIR=/usr/lib/virtualbox\n"
    )

    self.install_license("COPYING")
    self.install_license("COPYING.CDDL", name="LICENSE.CDDL")

    self.install_file(
        self.files_path / "60-vboxdrv.rules",
        "usr/lib/udev/rules.d",
        mode=0o644,
    )
    self.install_sysusers(
        self.files_path / "virtualbox.sysusers", name="virtualbox"
    )
    self.install_file(
        self.files_path / "vboxreload", "usr/bin", mode=0o755
    )
    self.install_link("usr/bin/rcvboxdrv", "vboxreload")
