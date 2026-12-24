pkgname = "serenity-lagom"
pkgver = "0.1.0"
pkgrel = 35
# The SDE release is built from these exact revisions; keep them in sync with
# serenity-desktop-environment's Meta/release-manifest.json (validated by
# scripts/check-release-pins.sh) and Meta/packaging/aur.
_libgui_commit = "cf32b35f5e98a32f64e9f2b2f52021885700c1c9"
_serenity_commit = "38aac4d0d986a9cf94f43515545388c969fa57a5"
_sde_commit = "51f681108e8f3b17fe351d9ada4b97892087bf32"
# Used only as the source of the wlroots protocol XMLs. The library and public
# headers come from the distribution's wlroots0.20 packages.
_wlroots_ver = "0.20.2"
hostmakedepends = [
    "bash",
    "bison",
    "cmake",
    "findutils",
    "flex",
    "gperf",
    "ninja",
    "patchelf",
    "perl",
    "pkgconf",
    "python",
    "python-pillow",
    "unzip",
    "wayland-progs",
    "zip",
]
makedepends = [
    "dbus-devel",
    "elfutils-devel",
    "elogind-devel",
    "freetype-devel",
    "glib-devel",
    "libdisplay-info-devel",
    "libdrm-devel",
    "libei-devel",
    "libinput-devel",
    "libliftoff-devel",
    "libpulse-devel",
    "libucontext-devel",
    "libunwind-nongnu-devel",
    "libxcb-devel",
    "libxkbcommon-devel",
    "linux-pam-devel",
    "mesa-devel",
    "mesa-gbm-devel",
    "pipewire-devel",
    "pixman-devel",
    "wayland-devel",
    "wayland-protocols",
    "wlroots0.20-devel",
    "xcb-util-wm-devel",
]
# The framework's own runtime dependencies. The desktop and application
# sub-packages add theirs.
depends = [
    "dbus-libs",
    "elfutils-libs",
    "elogind-libs",
    "fontconfig",
    "freetype",
    "glib",
    "libdisplay-info",
    "libdrm",
    "libei",
    "libglvnd",
    "libinput",
    "libpulse",
    "libucontext",
    "libunwind-nongnu",
    "libxcb",
    "libxkbcommon",
    "pipewire",
    "pipewire-libs",
    "pixman",
    "wayland",
    "xcb-util-wm",
]
pkgdesc = "SerenityOS framework, desktop environment and applications"
license = "BSD-2-Clause"
url = "https://github.com/jmalcolm137/serenity-desktop-environment"
source = [
    f"https://github.com/jmalcolm137/serenity-desktop-environment/archive/{_sde_commit}.tar.gz",
    f"https://gitlab.freedesktop.org/wlroots/wlroots/-/releases/{_wlroots_ver}/downloads/wlroots-{_wlroots_ver}.tar.gz",
    f"https://github.com/jmalcolm137/libgui-wayland/archive/{_libgui_commit}.tar.gz",
    f"https://github.com/jmalcolm137/serenity/archive/{_serenity_commit}.tar.gz",
]
source_paths = [
    "serenity-desktop-environment",
    "serenity-desktop-environment/third_party/wlroots",
    "libgui-wayland",
    "libgui-wayland/serenity",
]
sha256 = [
    "8742c24e89fd7357cc139a06ac88fea887cbbf2207794cf1cf19f17acb10f241",
    "80c567d2ed4efb2cfa6b077f22c7a710d9c78ba4e185a75e8694001114af0733",
    "b3e627037d73aeec6eaeb4d40a3c2dfdb383900bd32edb70689aedcfb5a33656",
    "7b5eaf037efc8979ae839de2848f0b5b90099a8197e67080bb10b515c32d1dbe",
]
hardening = ["!int"]
# Everything under usr/lib/sde is a self-contained prefix and is not meant to
# be fed through the distribution's usual soname/dependency mapping.
options = ["etcfiles", "!check", "!cross", "!debug", "!lto"]

# Lagom targets needed before the SDE shim can be compiled. These are the
# targets upstream's scripts/build-libgui.sh builds in its first phase.
_generated = [
    "generate_AudioClientEndpoint.h",
    "generate_AudioManagerClientEndpoint.h",
    "generate_AudioManagerServerEndpoint.h",
    "generate_AudioServerEndpoint.h",
    "generate_ClipboardClientEndpoint.h",
    "generate_ClipboardServerEndpoint.h",
    "generate_ConfigClientEndpoint.h",
    "generate_ConfigServerEndpoint.h",
    "generate_FileSystemAccessClientEndpoint.h",
    "generate_FileSystemAccessServerEndpoint.h",
    "generate_LaunchClientEndpoint.h",
    "generate_LaunchServerEndpoint.h",
    "generate_NotificationClientEndpoint.h",
    "generate_NotificationServerEndpoint.h",
    "generate_WindowClientEndpoint.h",
    "generate_WindowManagerClientEndpoint.h",
    "generate_WindowManagerServerEndpoint.h",
    "generate_WindowServerEndpoint.h",
]

# Targets from the SDE's scripts/lagom-libraries.sh.
_libs = [
    "AK",
    "LibAudio",
    "LibCompress",
    "LibConfig",
    "LibCore",
    "LibCoreBasic",
    "LibCoreMinimal",
    "LibCrypto",
    "LibDesktop",
    "LibFileSystem",
    "LibGUI",
    "LibGemini",
    "LibGfx",
    "LibHTTP",
    "LibIPC",
    "LibImageDecoderClient",
    "LibJS",
    "LibKeyboard",
    "LibLaunch",
    "LibLocale",
    "LibMain",
    "LibRIFF",
    "LibSQL",
    "LibTLS",
    "LibTextCodec",
    "LibThreading",
    "LibURL",
    "LibUnicode",
    "LibWeb",
    "LibWebSocket",
    "LibWebView",
]

# Libraries the application suite links against. They are part of the framework
# so both the desktop and the applications share one copy.
_support_libs = [
    "LibArchive",
    "LibCards",
    "LibChess",
    "LibCMake",
    "LibCodeComprehension",
    "LibCoredump",
    "LibCpp",
    "LibCppComprehension",
    "LibDebug",
    "LibDiff",
    "LibDSP",
    "LibEDID",
    "LibGL",
    "LibGLSL",
    "LibIMAP",
    "LibLanguageServer",
    "LibLine",
    "LibManual",
    "LibMaps",
    "LibPDF",
    "LibShell",
    "LibSymbolication",
    "LibVT",
]

# The SerenityOS application suite.
_apps = [
    "Taskbar",
    "Calculator",
    "PDFViewer",
    "3DFileViewer",
    "Tubes",
    "About",
    "AnalogClock",
    "Assistant",
    "Browser",
    "BrowserSettings",
    "Calendar",
    "CalendarSettings",
    "CertificateSettings",
    "CharacterMap",
    "ClockSettings",
    "DisplaySettings",
    "Escalator",
    "FileManager",
    "FontEditor",
    "GamesSettings",
    "Help",
    "HexEditor",
    "ImageViewer",
    "KeyboardMapper",
    "KeyboardSettings",
    "Mail",
    "MailSettings",
    "Maps",
    "MapsSettings",
    "MouseSettings",
    "NetworkSettings",
    "Presenter",
    "Run",
    "Screenshot",
    "Settings",
    "SpaceAnalyzer",
    "Spreadsheet",
    "SoundPlayer",
    "Piano",
    "Welcome",
    "Terminal",
    "SystemMonitor",
    "Debugger",
    "CrashReporter",
    "TerminalSettings",
    "TextEditor",
    "ThemeEditor",
    "UsersSettings",
    "VideoPlayer",
    "Weather",
    "PixelPaint",
    "2048",
    "BrickGame",
    "Chess",
    "ColorLines",
    "FlappyBug",
    "Flood",
    "GameOfLife",
    "Hearts",
    "MasterWord",
    "Minesweeper",
    "Snake",
    "Solitaire",
    "Spider",
    "ChessEngine",
    "Sudoku",
    "GMLPlayground",
    "HackStudio",
    "Profiler",
    "SQLStudio",
    "CatDog",
    "Eyes",
    "Gradient",
    "LibGfxDemo",
    "LibGfxScaleDemo",
    "Mandelbrot",
    "ModelGallery",
    "Screensaver",
    "Starfield",
    "WidgetGallery",
    "Magnifier",
    # Built with the app suite and spawned by HackStudio.
    "CppLanguageServer",
]

# The SDE's own programs: the compositor, services, portals and shell.
_desktop_programs = [
    "AccessDialog",
    "AppChooserDialog",
    "Audio",
    "AudioServer",
    "BatteryApplet",
    "ClipboardHistory",
    "ColorPicker",
    "FileChooserDialog",
    "ImageDecoder",
    "Keymap",
    "LaunchServer",
    "Network",
    "NotificationServer",
    "PrintDialog",
    "RequestServer",
    "ResourceGraph",
    "ScreenCastChooser",
    "ScreenshotOverlay",
    "sde-app",
    "sde-applet-host",
    "sde-auth-dialog",
    "sde-autostart",
    "sde-dpms",
    "sde-idle",
    "sde-lock",
    "sde-notifications",
    "sde-open",
    "sde-polkit-agent",
    "sde-session",
    "sde-settings-portal",
    "sde-trash",
    "SQLServer",
    "WebContent",
    "WifiApplet",
    "WindowServer",
    "WorkspacePicker",
    "xdg-desktop-portal-serenity",
]


def prepare(self):
    sde = self.chroot_cwd / "serenity-desktop-environment"
    wlr = sde / "third_party/wlroots"
    inc = wlr / "patched-include"
    proto = wlr / "build/protocol"

    # wlroots' public headers are C and use constructs C++ cannot parse.
    def strip_static(text):
        pos = 0
        while True:
            start = text.find("[static", pos)
            if start < 0:
                break
            end = text.find("]", start)
            if end < 0:
                break
            fields = text[start + 1 : end].split()
            fields = [f for f in fields[1:] if f != "restrict"]
            text = text[:start] + "[" + " ".join(fields) + "]" + text[end + 1 :]
            pos = start + 1
        return text

    # Rename the layer-shell namespace argument so the generated protocol
    # header is valid C++ too.
    x = self.srcdir / (
        "serenity-desktop-environment/third_party/wlroots/"
        "protocol/wlr-layer-shell-unstable-v1.xml"
    )
    x.write_text(
        x.read_text().replace('name="namespace"', 'name="layer_namespace"')
    )

    # The distro does not install generated protocol headers, and its C
    # headers need the same C++ compatibility edits the SDE's build script
    # normally applies. Keep a private patched header tree.
    self.do("rm", "-rf", inc, proto)
    self.do("mkdir", "-p", inc, proto)
    self.do("cp", "-a", "/usr/include/wlroots-0.20/.", inc)

    # The SDE build script looks for this file and otherwise tries to clone
    # wlroots. Point it at the distro package instead.
    pcdir = wlr / "install/lib/pkgconfig"
    self.do("mkdir", "-p", pcdir)
    self.do(
        "cp", "/usr/lib/pkgconfig/wlroots-0.20.pc", pcdir / "wlroots-0.20.pc"
    )

    patched = self.srcdir / (
        "serenity-desktop-environment/third_party/wlroots/patched-include"
    )
    for p in patched.rglob("*.h"):
        p.write_text(strip_static(p.read_text()))

    p = patched / "wlr/types/wlr_layer_shell_v1.h"
    p.write_text(
        p.read_text().replace("char *namespace;", "char *layer_namespace;")
    )

    # Generate the server-side protocol headers the public wlroots headers
    # include (layer-shell and output-power-management).
    xml_dir = self.srcdir / (
        "serenity-desktop-environment/third_party/wlroots/protocol"
    )
    for xml in sorted(xml_dir.glob("*.xml")):
        self.do(
            "wayland-scanner",
            "server-header",
            wlr / "protocol" / xml.name,
            proto / f"{xml.stem}-protocol.h",
        )

    # Configure the Lagom tree everything builds in. Network access is only
    # allowed in this phase, so fetch Serenity's configure-time downloads into
    # the cache here; the build phase then disables them.
    lg = self.chroot_cwd / "libgui-wayland"
    serenity = lg / "serenity"
    lagom = lg / "build/lagom"
    cache = lg / "caches"
    self.do(
        "cmake",
        "-S",
        serenity / "Meta/Lagom",
        "-B",
        lagom,
        "-GNinja",
        "-DBUILD_LAGOM=ON",
        "-DENABLE_LAGOM_LIBWEB=ON",
        "-DENABLE_LAGOM_LADYBIRD=OFF",
        "-DENABLE_CLANG_PLUGINS=OFF",
        "-DENABLE_LAGOM_CCACHE=OFF",
        "-DCMAKE_BUILD_TYPE=Release",
        f"-DSERENITY_CACHE_DIR={cache}",
        f"-DSDE_ROOT={sde}",
        allow_network=True,
    )


def patch(self):
    from cbuild.util import patch

    lg = self.srcdir / "libgui-wayland"
    sde = self.srcdir / "serenity-desktop-environment"

    patch.patch(
        self,
        sorted((lg / "patches").rglob("*.patch"), key=lambda p: p.name),
        wrksrc="libgui-wayland/serenity",
        apply_args=["--recount", "-C1"],
    )
    patch.patch(
        self,
        sorted((sde / "patches").glob("*.patch"))
        + sorted(self.patches_path.glob("*.patch")),
        wrksrc="libgui-wayland/serenity",
        apply_args=["--recount", "-C1"],
    )

    plist = sorted((self.template_path / "patches-sde").glob("*.patch"))
    if plist:
        patch.patch(
            self,
            plist,
            wrksrc="serenity-desktop-environment",
            apply_args=["--recount", "-C1"],
        )


def build(self):
    lg = self.chroot_cwd / "libgui-wayland"
    serenity = lg / "serenity"
    lagom = lg / "build/lagom"
    sde = self.chroot_cwd / "serenity-desktop-environment"
    wlr = sde / "third_party/wlroots"
    jobs = f"-j{self.make_jobs}"

    self.do(
        "cmake",
        "-S",
        serenity / "Meta/Lagom",
        "-B",
        lagom,
        "-GNinja",
        "-DBUILD_LAGOM=ON",
        "-DENABLE_LAGOM_LIBWEB=ON",
        "-DENABLE_LAGOM_LADYBIRD=OFF",
        "-DENABLE_CLANG_PLUGINS=OFF",
        "-DENABLE_LAGOM_CCACHE=OFF",
        "-DCMAKE_BUILD_TYPE=Release",
        f"-DSDE_ROOT={sde}",
        f"-DSERENITY_CACHE_DIR={lg}/caches",
        "-DENABLE_NETWORK_DOWNLOADS=OFF",
    )

    self.do("ninja", "-C", lagom, jobs, *_generated)
    self.do("ninja", "-C", lagom, jobs, *_libs, *_support_libs)
    self.do("ninja", "-C", lagom, jobs, "windowserver", "eglgpu")
    self.do("ninja", "-C", lagom, jobs, *_apps)

    # The desktop's own programs, linked against the Lagom tree just built.
    self.do(
        "bash",
        sde / "scripts/build-full-sde.sh",
        env={
            "SDE_PREBUILT_FRAMEWORK": "ON",
            "SDE_BUILD_APPS": "OFF",
            "LIBGUI_WAYLAND_ROOT": str(lg),
            "SDE_LIBGUI_WAYLAND_ROOT": str(lg),
            "SDE_LAGOM_BUILD_DIR": str(lagom),
            "SDE_SERENITY_BUILD_DIR": str(lagom),
            "SDE_SERENITY_SRC": str(serenity),
            "SERENITY_SRC": str(serenity),
            "BUILD": str(lagom),
            "BUILD_DIR": str(sde / "build"),
            "LD_LIBRARY_PATH": f"{lagom}/lib",
            "WLROOTS_SRC": str(wlr),
            "JOBS": str(self.make_jobs),
        },
    )


def install(self):
    lg = self.chroot_cwd / "libgui-wayland"
    lagom = lg / "build/lagom"
    sde = self.chroot_cwd / "serenity-desktop-environment"

    # The framework payload: libraries (including the app support libraries),
    # resources, manuals and the source/header tree for the devel package.
    self.do(
        "bash",
        sde / "scripts/install-framework.sh",
        "--destdir",
        self.chroot_destdir,
        "--prefix",
        "/usr/lib/sde",
        "--build",
        lagom,
        env={
            "LIBGUI_WAYLAND_ROOT": str(lg),
            "SERENITY": str(lg / "serenity"),
            "BUILD": str(lagom),
        },
    )
    # PartitionEditor is packaged separately as partition-editor.
    self.uninstall(
        "usr/lib/sde/share/res/apps/PartitionEditor.af", missing_ok=True
    )
    # The committed cross-toolchain stubs are not part of the installed
    # framework, and their libc.so/libc++.so would otherwise shadow the system
    # libraries when the package split scans for SONAME providers.
    self.uninstall(
        "usr/lib/sde/framework/serenity/Toolchain/Stubs",
        missing_ok=True,
    )

    # The desktop's programs, session files and system integration. This also
    # creates the sde-app wrapper and the sde-session launcher.
    self.do(
        "bash",
        sde / "scripts/install-sde.sh",
        "--destdir",
        self.chroot_destdir,
        "--prefix",
        "/usr/lib/sde",
        "--without-framework",
        env={
            "BUILD": str(lagom),
            "SERENITY": str(lg / "serenity"),
        },
    )

    # xdg-desktop-portal ships the system default portals.conf and owns that
    # path. Use the XDG_CONFIG_DIRS location instead, which takes precedence
    # for the SDE session without replacing a file owned by another package.
    self.uninstall("usr/share/xdg-desktop-portal/portals.conf", missing_ok=True)
    self.install_file(
        "serenity-desktop-environment/Base/xdg-desktop-portal/portals.conf",
        "etc/xdg/xdg-desktop-portal",
        name="portals.conf",
        mode=0o644,
    )

    # wlroots speaks Xcursor, but SerenityOS ships its cursor themes as PNGs
    # described by Config.ini. Translate both into /usr/share/icons so the
    # compositor and its clients use the original SerenityOS artwork.
    self.cp(self.files_path / "serenity-cursor-theme.py", ".")
    self.do(
        "python3",
        "serenity-cursor-theme.py",
        lg / "serenity/Base/res/cursor-themes",
        self.chroot_destdir,
    )

    # WindowServer and sde-theme-export link the private lagom libraries from
    # /usr/lib/sde/lib; libwlroots itself comes from the system wlroots0.20 package.
    self.do(
        "patchelf",
        "--set-rpath",
        "/usr/lib/sde/lib",
        self.chroot_destdir / "usr/lib/sde/bin/WindowServer",
    )
    self.do(
        "patchelf",
        "--set-rpath",
        "/usr/lib/sde/lib",
        self.chroot_destdir / "usr/lib/sde/bin/sde-theme-export",
    )
    self.install_dir("usr/bin")
    self.install_link(
        "usr/bin/sde-theme-export", "../lib/sde/bin/sde-theme-export"
    )
    self.install_file(
        self.files_path / "WindowServer.ini",
        "usr/lib/sde/share/etc",
        mode=0o644,
    )
    self.install_file(
        self.files_path / "50-sde-network.rules",
        "usr/share/polkit-1/rules.d",
        mode=0o644,
    )

    # Chimera uses dinit rather than systemd.
    self.uninstall("usr/lib/systemd")
    self.install_license("serenity-desktop-environment/LICENSE")
    self.install_license(
        "libgui-wayland/LICENSE", name="LICENSE.libgui-wayland"
    )
    # The desktop keeps its own license file, like the package it used to be.
    self.install_file(
        "serenity-desktop-environment/LICENSE",
        "usr/share/licenses/serenity-desktop",
        name="LICENSE",
        mode=0o644,
    )


@split("serenity-lagom-devel")
def _(self):
    self.subdesc = "development files and framework sources"
    self.depends += [self.parent]
    # The installed SerenityOS source tree contains prebuilt toolchain stubs.
    self.options = [
        "execstack",
        "foreignelf",
        "!scancmd",
        "!scanpkgconf",
        "!scanrundeps",
        "!scanshlibs",
        "!scantrigdeps",
    ]

    return ["usr/lib/sde/framework"]


@split("serenity-desktop-doc")
def _(self):
    self.subdesc = "desktop licenses"
    self.install_if = ["base-doc", self.with_pkgver("serenity-desktop")]
    return ["usr/share/licenses/serenity-desktop"]


@split("serenity-desktop")
def _(self):
    self.subdesc = "SerenityOS desktop environment on Wayland"
    # This split carries the desktop license file installed by install(); the
    # parent's SPDX expression is not inherited by split packages.
    self.license = "BSD-2-Clause"
    self._license_install = True
    self.options += ["etcfiles"]
    self.depends = [
        "at-spi2-core",
        "dbus",
        "dbus-libs",
        "elfutils-libs",
        "elogind-libs",
        "fontconfig",
        "freetype",
        "glib",
        "libdisplay-info",
        "libdrm",
        "libei",
        "libglvnd",
        "libinput",
        "libliftoff",
        "libpulse",
        "libseat-seatd",
        "libucontext",
        "libunwind-nongnu",
        "libxcb",
        "libxkbcommon",
        "linux-pam-libs",
        "mesa-gbm-libs",
        "pipewire",
        "pipewire-libs",
        "pixman",
        "polkit",
        "python-gobject",
        self.with_pkgver("serenity-lagom"),
        self.with_pkgver("serenity-apps"),
        self.with_pkgver("serenity-toolkit-theme"),
        "wayland",
        "wlroots0.20",
        "xcb-util-wm",
        "xdg-desktop-portal",
        "xwayland",
    ]
    # Provided by serenity-lagom; the shlib names are unversioned and not in a
    # standard libdir, so the scanner cannot infer the provider.
    self.ignore_shlibs = ["libwm.so", "libwindowserver.so"]
    return [
        *(f"usr/lib/sde/bin/{program}" for program in _desktop_programs),
        "usr/lib/sde/share/sde",
        "usr/lib/sde/share/etc",
        "usr/lib/sde/share/applications",
        "etc/xdg/sde-mimeapps.list",
        "etc/xdg/xdg-desktop-portal",
        "usr/share/applications",
        "usr/share/icons",
        "usr/share/wayland-sessions",
        "usr/share/dbus-1",
        "usr/share/polkit-1",
        "usr/share/xdg-desktop-portal",
    ]


@split("serenity-toolkit-theme")
def _(self):
    self.subdesc = "SDE host toolkit theming bridge (GTK 3/4, Qt 6, KDE)"
    self.license = "BSD-2-Clause"
    self.depends = [
        "dbus-libs",
        self.with_pkgver("serenity-lagom"),
    ]
    return [
        "usr/bin/sde-theme-export",
        "usr/lib/sde/bin/sde-theme-export",
    ]


@split("serenity-toolkit-theme-kde")
def _(self):
    self.subdesc = "KDE/Plasma platform theme integration for SDE"
    self.license = "BSD-2-Clause"
    self.options += ["empty"]
    self.depends = ["plasma-integration"]
    self.install_if = [
        self.with_pkgver("serenity-toolkit-theme"),
        "kcolorscheme",
    ]
    return []


@split("serenity-desktop-man")
def _(self):
    self.subdesc = "manual pages"
    # The manuals are framework payload; keep one copy and let this package
    # preserve the historical name and pull it in.
    self.options += ["empty"]
    self.depends = ["serenity-lagom-man"]
    self.install_if = ["base-man", self.with_pkgver("serenity-desktop")]
    return []


@split("serenity-apps")
def _(self):
    self.subdesc = "SerenityOS applications"
    self.depends = [self.with_pkgver("serenity-lagom")]
    # Unversioned framework libraries, provided by serenity-lagom.
    self.ignore_shlibs = ["libwm.so", "libwindowserver.so"]
    return [f"usr/lib/sde/bin/{app}" for app in _apps]
