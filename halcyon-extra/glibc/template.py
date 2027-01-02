pkgname = "glibc"
pkgver = "2.44"
pkgrel = 0
archs = ["x86_64"]
build_style = "makefile"
make_build_env = {"CFLAGS": "", "CXXFLAGS": "", "CPPFLAGS": "", "LDFLAGS": ""}
make_install_env = {"CFLAGS": "", "CXXFLAGS": "", "CPPFLAGS": "", "LDFLAGS": ""}
hostmakedepends = [
    "bison",
    "flex",
    "gawk",
    "ggrep",
    "gsed",
    "gtar",
    "perl",
    "python",
]
makedepends = ["linux-headers"]
# glibc is the only provider of its loader and runtime libraries
provides = ["gcompat=1.1.0-r3"]
replaces = ["gcompat"]
pkgdesc = "GNU C Library for glibc compatibility on musl systems"
license = "LGPL-2.1-or-later"
url = "https://www.gnu.org/software/libc"
source = f"$(GNU_SITE)/glibc/glibc-{pkgver}.tar.xz"
sha256 = "37f600f2bef3c5e8300147059568b2a2e40a7ad6ccc65ce942556d49429cc667"
tool_flags = {"CFLAGS": [], "CXXFLAGS": [], "LDFLAGS": []}
# glibc is built out-of-tree and does not use cbuild's compiler flags
hardening = ["!int", "!pie", "!scp", "!ssp", "!format", "!var-init"]
# the glibc test suite requires a full glibc system; lto is not for libc
options = ["!check", "!lto", "!relr"]
exec_wrappers = [
    ("/usr/bin/ggrep", "grep"),
    ("/usr/bin/gsed", "sed"),
    ("/usr/bin/gtar", "tar"),
]

_libdir = "/usr/lib/glibc"


def prepare(self):
    # Provide the target compiler with an isolated set of Linux UAPI headers.
    # The build host's /usr/include contains musl headers and must not leak
    # into the glibc build.
    self.mkdir("linux-headers", parents=True)
    for d in [
        "asm",
        "asm-generic",
        "cxl",
        "fwctl",
        "linux",
        "misc",
        "mtd",
        "rdma",
        "regulator",
        "scsi",
        "sound",
        "video",
        "xen",
    ]:
        self.do("cp", "-a", f"/usr/include/{d}", "linux-headers/")

    resinc = (
        self.do(
            "/usr/bin/clang",
            "-print-resource-dir",
            capture_output=True,
        )
        .stdout.decode()
        .strip()
    )

    crt_prefix = f"{resinc}/lib/x86_64-chimera-linux-musl"

    def _write_wrapper(name, compiler):
        path = self.cwd / name
        path.write_text(
            f"""#!/bin/sh
for arg in "$@"; do
    case "$arg" in
        --print-file-name=crtbegin*|-print-file-name=crtbegin*)
            echo "{crt_prefix}/clang_rt.crtbegin.o"
            exit 0
            ;;
        --print-file-name=crtend*|-print-file-name=crtend*)
            echo "{crt_prefix}/clang_rt.crtend.o"
            exit 0
            ;;
    esac
done
exec /usr/bin/{compiler} --sysroot=/ -nostdinc -isystem {resinc}/include "$@"
"""
        )
        path.chmod(0o755)

    _write_wrapper("cc-target", "clang")
    _write_wrapper("cxx-target", "clang++")


def configure(self):
    self.mkdir("build", parents=True)

    env = {
        "CC": str(self.chroot_cwd / "cc-target"),
        "CXX": str(self.chroot_cwd / "cxx-target"),
        "CPP": str(self.chroot_cwd / "cc-target") + " -E",
        "BUILD_CC": "/usr/bin/clang",
        "CFLAGS": "-O2 -g",
        "CXXFLAGS": "-O2 -g",
        "CPPFLAGS": "",
        "LDFLAGS": "",
    }

    self.do(
        str(self.chroot_cwd / "configure"),
        "--prefix=/usr",
        f"--libdir={_libdir}",
        f"--includedir={_libdir}/include",
        f"--libexecdir={_libdir}/libexec",
        "--sysconfdir=/etc",
        "--localstatedir=/var",
        "--mandir=/usr/share/man",
        "--infodir=/usr/share/info",
        "--build=x86_64-chimera-linux-musl",
        "--host=x86_64-linux-gnu",
        f"--with-headers={self.chroot_cwd / 'linux-headers'}",
        "--disable-werror",
        "--disable-nscd",
        "--disable-timezone-tools",
        "libc_cv_slibdir=" + _libdir,
        "libc_cv_rtlddir=" + _libdir,
        "libc_cv_complocaledir=" + _libdir + "/locale",
        wrksrc="build",
        env=env,
    )


def build(self):
    self.make.build(wrksrc="build")

    # Generate the minimal C.UTF-8 locale using the just-built loader and
    # localedef; the build host is the same architecture.
    self.mkdir("locale-build", parents=True)
    libdirs = [
        "",
        "math",
        "elf",
        "dlfcn",
        "nss",
        "nis",
        "rt",
        "resolv",
        "mathvec",
        "support",
        "misc",
        "debug",
        "nptl",
    ]
    libpath = ":".join(
        str(self.chroot_cwd / "build" / d)
        for d in libdirs
        if d
    ) + ":" + str(self.chroot_cwd / "build")
    self.do(
        str(self.chroot_cwd / "build/elf/ld.so"),
        "--library-path",
        libpath,
        str(self.chroot_cwd / "build/locale/localedef"),
        "-i",
        str(self.chroot_cwd / "localedata/locales/C"),
        "-f",
        str(self.chroot_cwd / "localedata/charmaps/UTF-8"),
        str(self.chroot_cwd / "locale-build/C.UTF-8"),
        env={
            "I18NPATH": str(self.chroot_cwd / "localedata"),
            "GCONV_PATH": str(self.chroot_cwd / "build/iconvdata"),
            "LC_ALL": "C",
        },
    )


def install(self):
    self.make.install(wrksrc="build")
    self.install_files("locale-build/C.UTF-8", "usr/lib/glibc/locale")


def post_install(self):
    root = self.destdir
    glibc = root / "usr/lib/glibc"

    # Keep all development files out of the global /usr/include and /usr/lib
    # namespace so they cannot interfere with musl or its headers.
    if (root / "usr/include").is_dir():
        self.mv(root / "usr/include", glibc / "include")
    self.mv(root / "usr/bin", glibc / "bin")
    self.mv(root / "sbin", glibc / "sbin")
    for f in (root / "usr/sbin").iterdir():
        self.mv(f, glibc / "sbin" / f.name)
    (root / "usr/sbin").rmdir()
    if (root / "usr/libexec").is_dir():
        self.mv(root / "usr/libexec", glibc / "libexec")

    # The moved ld.so link points at the old path.
    ldso = glibc / "bin/ld.so"
    ldso.unlink()
    ldso.symlink_to("../ld-linux-x86-64.so.2")

    # Let prebuilt binaries using the standard glibc interpreter path find
    # the private loader. /lib and /lib64 are symlinks to /usr/lib.
    self.install_link(
        "usr/lib/ld-linux-x86-64.so.2", "glibc/ld-linux-x86-64.so.2"
    )

    # No installation-specific configuration or translations are needed.
    self.rm(root / "etc/rpc", recursive=True, force=True)
    self.rm(root / "var", recursive=True, force=True)
    self.rm(root / "usr/share/locale", recursive=True, force=True)

    # glibc's install links getconf to immutable POSIX profiles. Break those
    # hardlinks so the packages only contain regular files.
    for f in root.rglob("*"):
        if f.is_symlink() or not f.is_file():
            continue
        st = f.stat()
        if st.st_nlink > 1:
            data = f.read_bytes()
            mode = st.st_mode & 0o7777
            f.unlink()
            f.write_bytes(data)
            f.chmod(mode)

    self.install_file("LICENSES", "usr/share/glibc")


@split("devel")
def _(self):
    self.depends = [self.with_pkgver("glibc")]
    self.options = ["!splitstatic"]
    return [
        "usr/lib/glibc/include",
        "usr/lib/glibc/*.a",
        "usr/lib/glibc/*.o",
        "usr/lib/glibc/*.so",
    ]
