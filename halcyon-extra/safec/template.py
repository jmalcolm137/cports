pkgname = "safec"
pkgver = "0.5.30"
pkgrel = 0
archs = ["x86_64", "aarch64"]
build_style = "cmake"
cmake_dir = "llvm"
hostmakedepends = [
    "cmake",
    "ninja",
    "patchelf",
    "perl",
    "pkgconf",
    "python",
    "zlib-ng-compat-devel",
]
makedepends = [
    "libatomic-chimera-devel",
    "linux-headers",
    "zlib-ng-compat-devel",
]
pkgdesc = "Compiler and static analyzer for memory-safe C and C++"
license = "Apache-2.0 WITH LLVM-exception"
url = "https://safe-c-project.github.io"
source = f"https://github.com/safe-c-project/safe-c/archive/refs/tags/safe-c-v{pkgver}.tar.gz"
sha256 = "22d40fdf6d47f35402b4e1c5d273f06feb609ee344a60d0dfa5cd1fc18739d87"
debug_level = 1
tool_flags = {
    "CFLAGS": ["-fPIC"],
    "CXXFLAGS": ["-fPIC"],
    "LDFLAGS": [],
}
# ubsan integer checks break LLVM's code generation on several targets.
hardening = ["!int"]
# The project is a full LLVM/Clang fork. Tests and LTO would multiply an
# already long build without changing the installed compiler.
options = ["!check", "!debug", "!cross", "!lto"]

match self.profile.arch:
    case "x86_64":
        _llvm_arch = "X86"
    case "aarch64":
        _llvm_arch = "AArch64"
    case _:
        broken = f"Unknown architecture: {self.profile.arch}"

configure_args = [
    "-DCMAKE_BUILD_TYPE=Release",
    "-DLLVM_ENABLE_PROJECTS=clang;lld",
    "-DCLANG_ENABLE_CIR=ON",
    f"-DLLVM_TARGETS_TO_BUILD={_llvm_arch}",
    f"-DLLVM_DEFAULT_TARGET_TRIPLE={self.profile.triplet}",
    f"-DLLVM_HOST_TRIPLE={self.profile.triplet}",
    "-DLLVM_ENABLE_ASSERTIONS=OFF",
    "-DLLVM_ENABLE_RUNTIMES=compiler-rt;libcxx;libcxxabi;libunwind",
    "-DLLVM_BUILD_LLVM_DYLIB=ON",
    "-DLLVM_LINK_LLVM_DYLIB=ON",
    "-DLLVM_ENABLE_RTTI=ON",
    "-DLLVM_ENABLE_PER_TARGET_RUNTIME_DIR=ON",
    "-DLLVM_ENABLE_LIBXML2=OFF",
    "-DLLVM_ENABLE_TERMINFO=OFF",
    "-DLLVM_ENABLE_LIBEDIT=OFF",
    "-DLLVM_ENABLE_LIBPFM=OFF",
    "-DLLVM_ENABLE_FFI=OFF",
    "-DLLVM_ENABLE_ZSTD=OFF",
    "-DLLVM_INCLUDE_TESTS=OFF",
    "-DLLVM_INCLUDE_BENCHMARKS=OFF",
    "-DLLVM_INCLUDE_EXAMPLES=OFF",
    "-DLLVM_INCLUDE_DOCS=OFF",
    "-DLLVM_INSTALL_UTILS=OFF",
    "-DCLANG_INCLUDE_TESTS=OFF",
    "-DCLANG_INCLUDE_DOCS=OFF",
    "-DCLANG_ENABLE_STATIC_ANALYZER=OFF",
    "-DCLANG_ENABLE_ARCMT=OFF",
    "-DCOMPILER_RT_USE_BUILTINS_LIBRARY=ON",
    "-DCOMPILER_RT_DEFAULT_TARGET_ONLY=ON",
    "-DCOMPILER_RT_BUILD_GWP_ASAN=OFF",
    "-DLIBCXX_CXX_ABI=libcxxabi",
    "-DLIBCXX_USE_COMPILER_RT=ON",
    "-DLIBCXX_ENABLE_STATIC_ABI_LIBRARY=OFF",
    "-DLIBCXX_HAS_MUSL_LIBC=ON",
    "-DLIBCXX_HARDENING_MODE=fast",
    "-DLIBCXX_ENABLE_SHARED=OFF",
    "-DLIBCXXABI_USE_LLVM_UNWINDER=ON",
    "-DLIBCXXABI_ENABLE_STATIC_UNWINDER=OFF",
    "-DLIBCXXABI_USE_COMPILER_RT=ON",
    "-DLIBCXXABI_ENABLE_SHARED=OFF",
    "-DLIBUNWIND_ENABLE_ASSERTIONS=OFF",
    "-DLIBUNWIND_USE_COMPILER_RT=ON",
    "-DLIBUNWIND_ENABLE_SHARED=OFF",
    "-DCLANG_DEFAULT_RTLIB=compiler-rt",
    "-DCLANG_DEFAULT_UNWINDLIB=libunwind",
    "-DCLANG_DEFAULT_CXX_STDLIB=libc++",
    "-DCMAKE_INSTALL_PREFIX=/usr/lib/safe-c",
    "-DCMAKE_INSTALL_RPATH=$ORIGIN/../lib",
    "-DCMAKE_BUILD_WITH_INSTALL_RPATH=ON",
]


def post_install(self):
    prefix = "usr/lib/safe-c"

    # The private LLVM shared library lives in the prefix's lib dir.
    for entry in (self.destdir / prefix / "bin").iterdir():
        if not entry.is_file() or entry.is_symlink():
            continue
        with open(entry, "rb") as handle:
            if handle.read(4) != b"\x7fELF":
                continue
        self.do(
            "patchelf",
            "--force-rpath",
            "--set-rpath",
            "$ORIGIN/../lib",
            str(self.chroot_destdir / entry.relative_to(self.destdir)),
        )

    # The wrapper scripts expect the compiler and its data in one tree.
    self.do(
        "install",
        "-Dm755",
        f"{self.chroot_cwd}/clang/utils/safe-c/safecc",
        f"{self.chroot_destdir}/{prefix}/bin/safecc",
    )
    self.do(
        "install",
        "-Dm755",
        f"{self.chroot_cwd}/clang/utils/safe-cxx/safec++",
        f"{self.chroot_destdir}/{prefix}/bin/safec++",
    )
    self.do(
        "ln",
        "-sfn",
        "clang",
        f"{self.chroot_destdir}/{prefix}/bin/clang-safe-c",
    )

    # safe-c-std: the checked C headers. Only the headers belong in the
    # installed tree; the source tree also carries tests and examples.
    self.install_dir(f"{prefix}/share/safe-c-std")
    for header in (self.cwd / "safe-c-std").glob("*.h"):
        self.do(
            "install",
            "-Dm644",
            f"{self.chroot_cwd}/safe-c-std/{header.name}",
            f"{self.chroot_destdir}/{prefix}/share/safe-c-std/{header.name}",
        )
    for tree in ["safe-c-types", "safe-cxx-std"]:
        self.do(
            "cp",
            "-a",
            f"{self.chroot_cwd}/{tree}",
            f"{self.chroot_destdir}/{prefix}/share/",
        )

    # The compiler uses the shared LLVM/Clang libraries and its own libc++
    # headers. The development headers and static LLVM archives are only for
    # embedding LLVM, so drop them from this runtime package.
    for path in [
        f"{prefix}/include/llvm*",
        f"{prefix}/include/clang*",
        f"{prefix}/lib/cmake",
        f"{prefix}/share/man",
        f"{prefix}/share/doc",
    ]:
        self.uninstall(path, glob=path.endswith("*"), missing_ok=True)
    self.uninstall(f"{prefix}/lib/*.a", glob=True, missing_ok=True)

    self.install_dir("usr/bin")
    self.install_link("usr/bin/safecc", "../lib/safe-c/bin/safecc")
    self.install_link("usr/bin/safec++", "../lib/safe-c/bin/safec++")

    self.install_license("LICENSE.TXT")
