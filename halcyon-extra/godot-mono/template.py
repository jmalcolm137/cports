pkgname = "godot-mono"
pkgver = "4.8"
pkgrel = 0
archs = ["x86_64"]
hostmakedepends = [
    "dotnet10",
    "gettext",
    "pkgconf",
    "scons",
    "wayland-progs",
]
makedepends = [
    "brotli-devel",
    "dbus-devel",
    "embree-devel",
    "enet-devel",
    "freetype-devel",
    "glslang-devel",
    "graphite2-devel",
    "libdecor-devel",
    "libogg-devel",
    "libpng-devel",
    "libpulse-devel",
    "libtheora-devel",
    "libvorbis-devel",
    "libwebp-devel",
    "libxkbcommon-devel",
    "linux-headers",
    "mbedtls-devel",
    "miniupnpc-devel",
    "pcre2-devel",
    "speechd-devel",
    "udev-devel",
    "wayland-devel",
    "wslay-devel",
    "zlib-ng-compat-devel",
    "zstd-devel",
]
depends = ["dotnet10"]
pkgdesc = "2D and 3D game engine"
subdesc = "C#/.NET support"
license = "MIT"
url = "https://godotengine.org"
source = f"https://github.com/godotengine/godot/releases/download/{pkgver}-stable/godot-{pkgver}-stable.tar.xz"
sha256 = "c2686fa37cee39830d25424722d9d17a2c942e062efab5792cc0faeae43303d4"
options = ["!cross"]

_scons_flags = [
    "platform=linuxbsd",
    "arch=x86_64",
    "production=yes",
    "use_llvm=yes",
    "use_static_cpp=no",
    # use profile settings for lto
    "lto=none",
    "engine_update_check=false",
    # don't dlopen system libraries
    "use_sowrap=false",
    "alsa=false",
    "x11=false",
    # devendored:
    "builtin_brotli=false",
    "builtin_certs=false",
    "builtin_embree=false",
    "builtin_enet=false",
    "builtin_freetype=false",
    "builtin_glslang=false",
    "builtin_graphite=false",
    "builtin_libogg=false",
    "builtin_libpng=false",
    "builtin_libtheora=false",
    "builtin_libvorbis=false",
    "builtin_libwebp=false",
    "builtin_mbedtls=false",
    "builtin_miniupnpc=false",
    "builtin_pcre2=false",
    "builtin_wslay=false",
    "builtin_zlib=false",
    "builtin_zstd=false",
    # https://github.com/godotengine/godot/issues/91401
    "builtin_harfbuzz=true",
    # https://github.com/godotengine/godot/issues/91401
    # https://github.com/godotengine/godot/issues/100301
    "builtin_icu4c=true",
    # also kept vendored:
    "builtin_clipper2=true",
    "builtin_msdfgen=true",
    "builtin_openxr=true",
    "builtin_recastnavigation=true",
    "builtin_rvo2_2d=true",
    "builtin_rvo2_3d=true",
    "builtin_squish=true",
    "builtin_xatlas=true",
]

_solutions = [
    "modules/mono/glue/GodotSharp/GodotSharp.sln",
    "modules/mono/editor/GodotTools/GodotTools.sln",
    "modules/mono/editor/Godot.NET.Sdk/Godot.NET.Sdk.sln",
]


def _dotnet_env(self):
    auxc = self.chroot_statedir / "aux"
    return {
        "HOME": str(auxc / "dotnet-home"),
        "DOTNET_ROOT": "/usr/lib/dotnet",
        "DOTNET_CLI_HOME": str(auxc / "dotnet-home"),
        "NUGET_PACKAGES": str(auxc / "nuget"),
        "DOTNET_CLI_TELEMETRY_OPTOUT": "1",
        "DOTNET_NOLOGO": "1",
        "DOTNET_SKIP_FIRST_TIME_EXPERIENCE": "1",
    }


def prepare(self):
    aux = self.statedir / "aux"
    auxc = self.chroot_statedir / "aux"
    for d in ["dotnet-home", "nuget", "nuget-source"]:
        path = aux / d
        self.rm(path, recursive=True, force=True)
        self.mkdir(path, parents=True)

    env = _dotnet_env(self)

    self.do(
        "python3",
        "-c",
        "import sys; sys.path.insert(0, 'modules/mono/build_scripts'); "
        "import build_assemblies; build_assemblies.generate_sdk_package_versions()",
        env=env,
    )
    # build() runs without network access, so prefetch NuGet packages here
    # and rewrite the project to use a local package feed.
    for sln in _solutions:
        self.do(
            "dotnet",
            "restore",
            sln,
            "-p:GodotSkipGenerated=true",
            env=env,
            allow_network=True,
        )

    self.do(
        "sh",
        "-c",
        f'find "{auxc}/nuget" -name "*.nupkg" '
        f'-exec cp -f {{}} "{auxc}/nuget-source/" \\;',
        env=env,
    )
    self.do(
        "sh",
        "-c",
        "cat > NuGet.config <<'EOF'\n"
        '<?xml version="1.0" encoding="utf-8"?>\n'
        "<configuration>\n"
        "  <packageSources>\n"
        "    <clear />\n"
        f'    <add key="local" value="{auxc}/nuget-source" />\n'
        "  </packageSources>\n"
        "</configuration>\n"
        "EOF",
        env=env,
    )
    for sln in _solutions:
        self.do(
            "dotnet",
            "restore",
            sln,
            "-p:GodotSkipGenerated=true",
            env=env,
            allow_network=True,
        )


def build(self):
    self.do(
        "scons",
        f"-j{self.make_jobs}",
        "target=editor",
        "module_mono_enabled=yes",
        *_scons_flags,
        "cflags=" + self.get_cflags(shell=True),
        "cxxflags=" + self.get_cxxflags(shell=True),
        "linkflags=" + self.get_ldflags(shell=True),
        "import_env_vars=CCACHE_DIR",  # fuck you scons
        env={
            "BUILD_NAME": "chimera_linux",
        },
    )
    self.do(
        "bin/godot.linuxbsd.editor.x86_64.llvm.mono",
        "--headless",
        "--generate-mono-glue",
        "modules/mono/glue",
        env=_dotnet_env(self),
    )
    self.do(
        "python3",
        "./modules/mono/build_scripts/build_assemblies.py",
        "--godot-output-dir",
        "bin",
        "--godot-platform",
        "linuxbsd",
        env=_dotnet_env(self),
    )


def install(self):
    self.install_license("LICENSE.txt")
    self.install_file(
        "bin/godot.linuxbsd.editor.x86_64.llvm.mono",
        "usr/lib/godot-mono",
        mode=0o755,
        name="godot",
    )
    self.install_files("bin/GodotSharp", "usr/lib/godot-mono")
    self.install_dir("usr/bin")
    self.install_link("usr/bin/godot-mono", "../lib/godot-mono/godot")
