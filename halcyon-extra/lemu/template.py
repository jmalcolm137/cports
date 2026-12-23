pkgname = "lemu"
pkgver = "11.1.93_git20261223"
pkgrel = 0
build_style = "gnu_configure"
_commit = "0d9aaf29fc9fa93385c13eb3f0372e8f768b1737"
_keycodemap_commit = "f5772a62ec52591ff6870b7e8ef32482371f22c6"
_targets = [
    "mips64el",
    "mips64",
    "alpha",
    "i386",
    "ppc",
    "ppc64",
    "hppa",
    "sparc",
    "sparc64",
    "m68k",
    "ia64",
    "x86_64",
    "arm",
]
configure_args = [
    "--with-suffix=lemu",
    "--bindir=/usr/lib/lemu/bin",
    "--libexecdir=/usr/lib/lemu",
    "--datadir=/usr/lib",
    "--enable-bpf",
    "--enable-cap-ng",
    "--enable-capstone",
    "--enable-curl",
    "--enable-curses",
    "--enable-dbus-display",
    "--enable-docs",
    "--enable-gtk",
    "--enable-guest-agent",
    "--enable-jack",
    "--enable-kvm",
    "--enable-libdw",
    "--enable-libnfs",
    "--enable-libssh",
    "--enable-linux-aio",
    "--enable-linux-io-uring",
    "--enable-lzo",
    "--enable-numa",
    "--enable-pie",
    "--enable-rdp",
    "--enable-sdl",
    "--enable-seccomp",
    "--enable-snappy",
    "--enable-system",
    "--enable-tpm",
    "--enable-usb-redir",
    "--enable-vhost-net",
    "--enable-virglrenderer",
    "--enable-virtfs",
    "--enable-vnc",
    "--enable-vnc-jpeg",
    "--enable-zstd",
    "--disable-bsd-user",
    "--disable-debug-info",
    "--disable-download",
    "--disable-linux-user",
    "--disable-oss",
    "--disable-tests",
    "--disable-werror",
    "--disable-xen",
    "--audio-drv-list=pa,pipewire,jack,sdl",
    "--target-list=" + ",".join(f"{t}-softmmu" for t in _targets),
]
configure_gen = []
hostmakedepends = [
    "bash",
    "bison",
    "bzip2",
    "flex",
    "gettext",
    "meson",
    "ninja",
    "perl",
    "pkgconf",
    "python-sphinx",
    "python-sphinx_rtd_theme",
]
makedepends = [
    "bzip2-devel",
    "capstone-devel",
    "curl-devel",
    "dinit-chimera",
    "dtc-devel",
    "elfutils-devel",
    "fuse-devel",
    "glib-devel",
    "gnutls-devel",
    "gtk+3-devel",
    "keyutils-devel",
    "libaio-devel",
    "libbpf-devel",
    "libcacard-devel",
    "libcap-ng-devel",
    "libcbor-devel",
    "libdrm-devel",
    "libiscsi-devel",
    "libjpeg-turbo-devel",
    "libnfs-devel",
    "libpulse-devel",
    "libsasl-devel",
    "libseccomp-devel",
    "libslirp-devel",
    "libssh-devel",
    "liburing-devel",
    "libusb-devel",
    "linux-headers",
    "linux-pam-devel",
    "lzo-devel",
    "ncurses-devel",
    "nss-devel",
    "numactl-devel",
    "pcsc-lite-devel",
    "pipewire-devel",
    "pipewire-jack-devel",
    "pixman-devel",
    "sdl2-compat-devel",
    "sdl2_image-devel",
    "snappy-devel",
    "usbredir-devel",
    "virglrenderer-devel",
    "vte-gtk3-devel",
    "zlib-ng-compat-devel",
    "zstd-devel",
]
pkgdesc = "Fork of QEMU focused on emulating old computers, with an MCP server"
license = "GPL-2.0-only AND LGPL-2.1-only"
url = "https://github.com/tenox7/lemu"
source = [
    f"{url}/archive/{_commit}.tar.gz",
    f"https://gitlab.com/qemu-project/keycodemapdb/-/archive/{_keycodemap_commit}.tar.gz",
]
source_paths = [".", "subprojects/keycodemapdb"]
sha256 = [
    "6d04f286a7e8ec1df8d01584e2fab8293ce5c76e18d6b60bee964953880b6943",
    "d014b53382dbb17b8196ad12f50de7f20d0ef1b9f7d54b0be51a6cbb14209195",
]
tool_flags = {
    # see libbpf comment about bpf headers
    "CFLAGS": ["-I/usr/include/bpf/uapi"],
    "CXXFLAGS": ["-I/usr/include/bpf/uapi"],
}
# firmware blobs are foreign-arch ELF files and must not be stripped
_firmware_files = [
    "usr/lib/lemu/hexagon_*",
    "usr/lib/lemu/hppa-firmware*.img",
    "usr/lib/lemu/ia64-firmware.bin",
    "usr/lib/lemu/openbios-*",
    "usr/lib/lemu/palcode-clipper",
    "usr/lib/lemu/s390-ccw.img",
    "usr/lib/lemu/u-boot.e500",
]
nostrip_files = _firmware_files
nopie_files = _firmware_files
file_modes = {
    "usr/lib/lemu/qemu-bridge-helper": ("root", "root", 0o4755),
}
# there are integer overflows all over the emulator
hardening = ["!int"]
# firmware blobs contain foreign-arch ELF binaries
options = ["!cross", "!check", "foreignelf", "execstack"]

if self.profile.endian == "little":
    configure_args += ["--enable-spice"]
    makedepends += ["spice-devel", "spice-protocol"]
else:
    configure_args += ["--disable-spice"]

if self.profile.wordsize == 32:
    broken = "not supported anymore"


def init_configure(self):
    ljobs = min(4, self.make_jobs)
    # qemu links a lot of big exes at once so ensure there is not more than four
    self.configure_args += [f"-Dbackend_max_links={ljobs}"]


def post_install(self):
    self.install_dir("usr/bin")
    if (self.destdir / "usr/lib/lemu/bin/qemu-ga").exists():
        self.install_service(self.files_path / "lemu-ga")

    self.install_tmpfiles(self.files_path / "tmpfiles.conf")
    self.install_sysusers(self.files_path / "lemu.conf")
    self.install_file(self.files_path / "bridge.conf", "usr/lib/lemu")

    self.uninstall("usr/share/doc")
    # translations use the qemu gettext domain and would collide with qemu-locale
    self.uninstall("usr/share/locale")
    # keep the plugin API header out of qemu's namespace
    if (self.destdir / "usr/include/qemu-plugin.h").exists():
        self.install_dir("usr/include/lemu")
        self.rename(
            "usr/include/qemu-plugin.h",
            "usr/include/lemu/qemu-plugin.h",
            relative=False,
        )

    bindir = self.destdir / "usr/lib/lemu/bin"

    def link_bin(src, name):
        if (bindir / src).exists():
            self.install_link(f"usr/bin/{name}", f"../lib/lemu/bin/{src}")

    link_bin("lemu-mcp", "lemu-mcp")
    for target in _targets:
        link_bin(f"qemu-system-{target}", f"lemu-system-{target}")
    link_bin("qemu-img", "lemu-img")
    link_bin("qemu-io", "lemu-io")
    link_bin("qemu-nbd", "lemu-nbd")
    link_bin("qemu-storage-daemon", "lemu-storage-daemon")
    link_bin("qemu-edid", "lemu-edid")
    link_bin("qemu-keymap", "lemu-keymap")
    link_bin("elf2dmp", "lemu-elf2dmp")
    link_bin("qemu-ga", "lemu-ga")
    link_bin("qemu-pr-helper", "lemu-pr-helper")
    link_bin("qemu-vmsr-helper", "lemu-vmsr-helper")

    # avoid colliding with qemu man pages
    manbase = self.destdir / "usr/share/man"
    if manbase.exists():
        for man in manbase.rglob("qemu*"):
            if man.is_file():
                man.rename(man.with_name(man.name.replace("qemu", "lemu", 1)))

    # datadir is /usr/lib, so move desktop/icons to their standard paths
    desktop = self.destdir / "usr/lib/applications/qemu.desktop"
    if desktop.exists():
        desktop.write_text(desktop.read_text().replace("Icon=qemu", "Icon=lemu"))
        self.install_dir("usr/share/applications")
        desktop.rename(self.destdir / "usr/share/applications/lemu.desktop")
        self.uninstall("usr/lib/applications")
    icondir = self.destdir / "usr/lib/icons"
    if icondir.exists():
        for icon in icondir.rglob("qemu.*"):
            target_dir = self.destdir / "usr/share/icons" / icon.parent.relative_to(
                icondir
            )
            target_dir.mkdir(parents=True, exist_ok=True)
            icon.rename(target_dir / icon.name.replace("qemu.", "lemu."))
        self.uninstall("usr/lib/icons")


@split("guest-agent")
def _(self):
    self.pkgdesc = "LEMU guest agent"
    self.depends = []

    return [
        "usr/lib/dinit.d/lemu-ga",
        "usr/bin/lemu-ga",
        "usr/lib/lemu/bin/qemu-ga",
    ]


@split("img")
def _(self):
    self.pkgdesc = "LEMU tools for manipulating disk images"
    self.depends = []

    return [
        "usr/bin/lemu-img",
        "usr/bin/lemu-io",
        "usr/bin/lemu-nbd",
        "usr/bin/lemu-storage-daemon",
        "usr/lib/lemu/bin/qemu-img",
        "usr/lib/lemu/bin/qemu-io",
        "usr/lib/lemu/bin/qemu-nbd",
        "usr/lib/lemu/bin/qemu-storage-daemon",
    ]


@split("tools")
def _(self):
    self.pkgdesc = "LEMU support tools"
    self.depends = []

    return [
        "?usr/bin/lemu-edid",
        "?usr/bin/lemu-keymap",
        "?usr/bin/lemu-elf2dmp",
        "?usr/bin/lemu-vmsr-helper",
        "?usr/lib/lemu/bin/qemu-edid",
        "?usr/lib/lemu/bin/qemu-keymap",
        "?usr/lib/lemu/bin/elf2dmp",
        "?usr/lib/lemu/bin/qemu-vmsr-helper",
    ]


@split("pr-helper")
def _(self):
    self.pkgdesc = "LEMU persistent reservation helper"
    self.depends = []

    return [
        "usr/bin/lemu-pr-helper",
        "usr/lib/lemu/bin/qemu-pr-helper",
    ]


@split("vhost-user-gpu")
def _(self):
    self.pkgdesc = "LEMU vhost-user GPU device"
    self.depends = []

    return [
        "usr/lib/lemu/vhost-user-gpu",
        "usr/lib/lemu/vhost-user",
    ]


def _spkg(sname):
    @split(f"system-{sname}")
    def _(self):
        self.pkgdesc = f"LEMU system emulator for {sname}"
        self.depends = [self.parent]

        return [
            f"usr/bin/lemu-system-{sname}",
            f"usr/lib/lemu/bin/qemu-system-{sname}",
        ]


for _t in _targets:
    _spkg(_t)
