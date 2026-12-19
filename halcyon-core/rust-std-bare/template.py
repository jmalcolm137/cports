pkgname = "rust-std-bare"
pkgver = "1.100.1"
pkgrel = 1
# only the target Halcyon uses
archs = ["x86_64"]
makedepends = ["rust", "rust-src"]
depends = [f"rust~{pkgver}"]
pkgdesc = "Bare-metal Rust standard library for x86_64-unknown-none"
license = "MIT OR Apache-2.0"
url = "https://rust-lang.org"
source = [
    f"!https://raw.githubusercontent.com/rust-lang/rust/{pkgver}/LICENSE-MIT>LICENSE-MIT.txt",
    f"!https://raw.githubusercontent.com/rust-lang/rust/{pkgver}/LICENSE-APACHE>LICENSE-APACHE.txt",
]
sha256 = [
    "b71bd43a069ca0641a9ecfe585ca7b3c53b5cc1608f8b68321168698e28b5ea1",
    "62c7a1e35f56406896d7aa7ca52d0cc0d272ac022b5d2796e7d6905db8a3636a",
]
# prebuilt rlibs for the kernel target
options = ["!check", "!strip", "!lto", "!debug"]

_hash = "0000000000000000"


def build(self):
    base = "/usr/lib/rustlib/src/rust/library"
    env = {"RUSTC_BOOTSTRAP": "1"}
    self.do(
        "rustc",
        "--edition=2024",
        "--crate-name",
        "core",
        "--crate-type",
        "rlib",
        "--target=x86_64-unknown-none",
        "--sysroot=/dev/null",
        "-C",
        "opt-level=2",
        "-C",
        "panic=abort",
        "-C",
        "codegen-units=1",
        "-C",
        f"extra-filename=-{_hash}",
        "-Zforce-unstable-if-unmarked=yes",
        "--cap-lints=allow",
        "--out-dir",
        ".",
        f"{base}/core/src/lib.rs",
        env=env,
    )
    self.do(
        "rustc",
        "--edition=2024",
        "--crate-name",
        "compiler_builtins",
        "--crate-type",
        "rlib",
        "--target=x86_64-unknown-none",
        "--sysroot=/dev/null",
        "--extern",
        f"core=libcore-{_hash}.rlib",
        "-C",
        "opt-level=2",
        "-C",
        "panic=abort",
        "-C",
        "codegen-units=10000",
        "-C",
        f"extra-filename=-{_hash}",
        "-Zforce-unstable-if-unmarked=yes",
        "--cap-lints=allow",
        "--cfg",
        'feature="compiler-builtins"',
        "--cfg",
        'feature="mem"',
        "--cfg",
        'feature="unmangled-names"',
        "--cfg",
        "intrinsics_enabled",
        "--cfg",
        "optimizations_enabled",
        "--cfg",
        "mem_unaligned",
        "--out-dir",
        ".",
        f"{base}/compiler-builtins/compiler-builtins/src/lib.rs",
        env=env,
    )


def install(self):
    self.install_license(
        self.sources_path / "LICENSE-MIT.txt", name="LICENSE-MIT"
    )
    self.install_license(
        self.sources_path / "LICENSE-APACHE.txt", name="LICENSE-APACHE"
    )
    dest = "usr/lib/rustlib/x86_64-unknown-none/lib"
    self.install_file(f"libcore-{_hash}.rlib", dest)
    self.install_file(f"libcompiler_builtins-{_hash}.rlib", dest)
