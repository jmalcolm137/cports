pkgname = "ladybird-engine-without-avx"
pkgver = "0.1.0_git20261210"
pkgrel = 1
archs = ["x86_64"]
hostmakedepends = [
    "autoconf",
    "autoconf-archive",
    "automake",
    "bash",
    "bison",
    "cargo-auditable",
    "clang",
    "cmake",
    "curl",
    "findutils",
    "flex",
    "git",
    "gn",
    "gperf",
    "libtool",
    "lld",
    "nasm",
    "ninja",
    "patchelf",
    "perl",
    "pkgconf",
    "python",
    "unzip",
    "zip",
]
makedepends = [
    "curl-devel",
    "fontconfig-devel",
    "freetype-devel",
    "glib-devel",
    "glslang",
    "harfbuzz-devel",
    "icu-devel",
    "libavif-devel",
    "libdrm-devel",
    "libedit-devel",
    "libjpeg-turbo-devel",
    "libpng-devel",
    "libpsl-devel",
    "libtommath-devel",
    "libucontext-devel",
    "libwebp-devel",
    "libxcb-devel",
    "libxml2-devel",
    "linux-headers",
    "mesa-devel",
    "openssl3-devel",
    "qt6-qtbase-devel",
    "qt6-qtbase-private-devel",
    "qt6-qtpositioning-devel",
    "qt6-qtwayland-devel",
    "rust-std",
    "sdl3-devel",
    "serenity-lagom-devel",
    "sqlite-devel",
    "vulkan-headers",
    "vulkan-loader-devel",
    "wayland-devel",
    "wayland-protocols",
    "woff2-devel",
    "xcb-util-wm-devel",
    "zlib-ng-compat-devel",
]
depends = ["fonts-liberation"]
provides = ["ladybird-engine=0.1.0_git20261210-r0"]
# This package is the compatibility build for pre-AVX x86-64 machines. It
# replaces the optimized engine at the same installed paths.
replaces = ["ladybird-engine", "ladybird-sde<0.1.0_git20261202-r0"]
pkgdesc = "Ladybird web browser engine without AVX for older x86-64 CPUs"
license = "BSD-2-Clause"
url = "https://github.com/jmalcolm137/ladybird-sde"
_commit = "78841a2b516423db7e82ef329108fc12fc82a117"
source = f"{url}/archive/{_commit}.tar.gz"
sha256 = "097c002897dbf702667a177af6b3c8dbd3667baae0dbfdbee9023441de53acea"
# These are private, bundled copies and must not provide the system sonames.
skip_providers = ["usr/lib/sde/lib/ladybird/*"]
# vcpkg and the SDE framework make cross builds impractical.
options = ["!check", "!cross", "!debug"]


def _env(self, offline=False):
    renv = {
        "LADYBIRD_SOURCE_DIR": str(self.chroot_cwd),
        "LADYBIRD_MAIN_SOURCE_DIR": str(self.chroot_cwd),
        "VCPKG_ROOT": str(self.chroot_cwd / "Build/vcpkg-release"),
        "VCPKG_DISABLE_METRICS": "true",
        "CARGO_HOME": str(self.chroot_cwd / ".cargo-home"),
        "VCPKG_MAX_CONCURRENCY": str(self.make_jobs),
        "CFLAGS": "-march=x86-64",
        "CXXFLAGS": "-march=x86-64",
        "LDFLAGS": "",
        # CMake passes this to cargo per target, but a cargo invocation that
        # bypasses that (or an environment flag) must not undo it.
        "RUSTFLAGS": "-Ctarget-cpu=x86-64",
    }
    if offline:
        renv["CARGO_NET_OFFLINE"] = "true"
    return renv


def prepare(self):
    (self.cwd / "REVISION").write_text(f"{_commit}\n")

    env = _env(self)
    self.do(
        "python3",
        "Meta/ladybird.py",
        "vcpkg",
        "--preset",
        "Release",
        "--jobs",
        str(self.make_jobs),
        env=env,
        allow_network=True,
    )
    self.do(
        "cargo",
        "fetch",
        "--locked",
        env=env,
        allow_network=True,
    )

    # vcpkg downloads a glibc-only gn; use the distribution's musl build
    gnport = self.cwd / "Meta/CMake/vcpkg/overlay-ports/vcpkg-tool-gn"
    gnport.mkdir(parents=True, exist_ok=True)
    (gnport / "vcpkg.json").write_text(
        """{
  "name": "vcpkg-tool-gn",
  "version-date": "2025-08-05",
  "port-version": 2,
  "description": "GN build system",
  "homepage": "https://gn.googlesource.com/gn/",
  "license": null,
  "supports": "native"
}
"""
    )
    (gnport / "portfile.cmake").write_text(
        """set(VCPKG_POLICY_EMPTY_PACKAGE enabled)

file(MAKE_DIRECTORY "${CURRENT_PACKAGES_DIR}/tools/gn")
file(COPY "/usr/bin/gn" DESTINATION "${CURRENT_PACKAGES_DIR}/tools/gn")
file(MAKE_DIRECTORY "${CURRENT_PACKAGES_DIR}/share/gn")
file(WRITE "${CURRENT_PACKAGES_DIR}/share/gn/version.txt" "system")
"""
    )

    # Upstream's install rules use CMake's runtime dependency resolver to
    # collect the vcpkg libraries. On musl it cannot resolve libc.so (a linker
    # script) or the distribution's Qt libraries. The template installs the
    # complete vcpkg library directory explicitly below instead.
    vcpkg_install = self.cwd / "Meta/CMake/install_vcpkg_libraries.cmake"
    vcpkg_install.write_text(
        vcpkg_install.read_text().replace(
            "set(LADYBIRD_INSTALLS_VCPKG_LIBRARIES ON)",
            "set(LADYBIRD_INSTALLS_VCPKG_LIBRARIES OFF)",
        )
    )

    # The Linux packaging path hardcodes /opt/ladybird for the /usr/bin
    # launcher and the desktop entry's Exec. This package installs the browser
    # into the SDE prefix instead.
    cmake_options = self.cwd / "Meta/CMake/cmake_options.cmake"
    cmake_options.write_text(
        cmake_options.read_text().replace(
            'set(LADYBIRD_PACKAGE_INSTALL_PREFIX "/opt/ladybird")',
            'set(LADYBIRD_PACKAGE_INSTALL_PREFIX "/usr/lib/sde")',
        )
    )

    # This compatibility build must run on the 2009 Core 2 MacBook, which has
    # SSE4.1 but no AVX and no SSE4.2/POPCNT.
    compile_options = self.cwd / "Meta/CMake/compile_options.cmake"
    compile_options.write_text(
        compile_options.read_text()
        .replace("-march=x86-64-v2", "-march=x86-64")
        .replace("-Ctarget-cpu=x86-64-v2", "-Ctarget-cpu=x86-64")
        # Also catch the native branch: a distribution build of this package
        # must never depend on the machine that happened to build it.
        .replace("-march=native", "-march=x86-64")
        .replace("-Ctarget-cpu=native", "-Ctarget-cpu=x86-64")
    )

    self.do(
        "cmake",
        "--preset",
        "Release",
        "-S",
        ".",
        "-B",
        "Build/release",
        f"-DCMAKE_C_COMPILER={self.get_tool('CC')}",
        f"-DCMAKE_CXX_COMPILER={self.get_tool('CXX')}",
        "-DCMAKE_MAKE_PROGRAM=/usr/bin/ninja",
        "-DCMAKE_INSTALL_PREFIX=/usr/lib/sde",
        "-DCMAKE_INSTALL_BINDIR=bin",
        "-DCMAKE_INSTALL_LIBDIR=lib/ladybird",
        "-DCMAKE_INSTALL_LIBEXECDIR=libexec",
        "-DCMAKE_INSTALL_DATADIR=share",
        "-DLADYBIRD_BUILD_QT_UI=OFF",
        "-DLADYBIRD_PACKAGE_INSTALL_PREFIX=/usr/lib/sde",
        "-DLADYBIRD_BASELINE_CPU_TARGET=ON",
        "-DENABLE_CLANG_PLUGINS=OFF",
        "-DENABLE_INSTALL_FREEDESKTOP_FILES=OFF",
        "-DENABLE_INSTALL_HEADERS=OFF",
        "-DENABLE_LTO_FOR_RELEASE=OFF",
        "-DENABLE_NETWORK_DOWNLOADS=ON",
        "-DBUILD_TESTING=OFF",
        env=env,
        allow_network=True,
    )


def build(self):
    env = _env(self, offline=True)
    self.do(
        "cmake",
        "--build",
        "Build/release",
        "--target",
        "LadybirdEngine",
        "WebDriver",
        f"-j{self.make_jobs}",
        env=env,
    )


def install(self):
    self.install_license("LICENSE")

    self.do(
        "cmake",
        "--install",
        "Build/release",
        "--component",
        "ladybird_Runtime",
        env={"DESTDIR": str(self.chroot_destdir)},
    )

    # The compatibility package is only the engine host and its helpers. The
    # SDE frontend and the Qt browser stay with their own packages.
    self.uninstall("usr/lib/sde/bin/ladybird-driver", missing_ok=True)
    self.install_file(
        self.files_path / "ladybird-engine-host",
        "usr/lib/sde/bin",
        mode=0o755,
    )

    self.install_dir("usr/lib/sde/lib/ladybird")
    self.do(
        "cp",
        "-a",
        f"{self.chroot_cwd}/Build/release/vcpkg_installed/"
        "x64-linux-dynamic/lib/.",
        f"{self.chroot_destdir}/usr/lib/sde/lib/ladybird/",
    )
    self.uninstall("usr/lib/sde/lib/ladybird/*.a", glob=True, missing_ok=True)
    self.uninstall("usr/lib/sde/lib/ladybird/pkgconfig", missing_ok=True)


def post_install(self):
    libexec = self.destdir / "usr/lib/sde/libexec"
    if libexec.is_dir():
        for entry in libexec.iterdir():
            if entry.is_file() and not entry.is_symlink():
                self.do(
                    "patchelf",
                    "--force-rpath",
                    "--set-rpath",
                    "$ORIGIN/../lib/ladybird",
                    str(self.chroot_destdir / entry.relative_to(self.destdir)),
                )

    libdir = self.destdir / "usr/lib/sde/lib/ladybird"
    if libdir.is_dir():
        for entry in libdir.rglob("*.so*"):
            if entry.is_file() and not entry.is_symlink():
                self.do(
                    "patchelf",
                    "--force-rpath",
                    "--set-rpath",
                    "$ORIGIN",
                    str(self.chroot_destdir / entry.relative_to(self.destdir)),
                )
