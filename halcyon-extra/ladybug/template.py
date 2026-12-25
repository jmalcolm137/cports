pkgname = "ladybug"
pkgver = "1.0.4"
pkgrel = 0
archs = ["x86_64"]
hostmakedepends = [
    "dotnet10",
    "godot-mono",
]
depends = ["godot-mono"]
pkgdesc = "Arcade remake of the game Lady Bug"
license = "MIT"
url = "https://github.com/egofree71/LadyBug"
source = f"{url}/archive/refs/tags/v{pkgver}.tar.gz"
sha256 = "f96be7a128ef98f9b93dc7eb424c1627ea1b4b07f837c37effa34a00ede436fe"
# upstream has no automated test suite
options = ["!check", "!cross"]

_dotnet_env = {
    "DOTNET_ROOT": "/usr/lib/dotnet",
    "DOTNET_CLI_HOME": "/tmp/dotnet-home",
    "NUGET_PACKAGES": "/tmp/nuget",
    "DOTNET_CLI_TELEMETRY_OPTOUT": "1",
    "DOTNET_NOLOGO": "1",
    "DOTNET_SKIP_FIRST_TIME_EXPERIENCE": "1",
}


def build(self):
    self.do(
        "dotnet",
        "build",
        "LadyBug.csproj",
        "-c",
        "Debug",
        env=_dotnet_env,
    )
    self.do(
        "godot-mono",
        "--headless",
        "--path",
        ".",
        "--import",
        env=_dotnet_env,
    )


def install(self):
    self.install_license("LICENSE")
    for directory in ["assets", "data", "scenes", "scripts"]:
        self.install_files(directory, "usr/share/ladybug")
    for filename in ["project.godot", "icon.svg", "icon.svg.import"]:
        self.install_file(filename, "usr/share/ladybug")
    self.install_files(".godot/imported", "usr/share/ladybug/.godot")
    for filename in [".gdignore", "global_script_class_cache.cfg", "uid_cache.bin"]:
        self.install_file(f".godot/{filename}", "usr/share/ladybug/.godot")
    for filename in [
        "LadyBug.dll",
        "LadyBug.deps.json",
        "LadyBug.runtimeconfig.json",
    ]:
        self.install_file(
            f".godot/mono/temp/bin/Debug/{filename}",
            "usr/share/ladybug/.godot/mono/temp/bin/Debug",
        )
    self.install_file(
        self.files_path / "ladybug", "usr/bin", mode=0o755, name="ladybug"
    )
    self.install_file(
        self.files_path / "ladybug.desktop", "usr/share/applications"
    )
    self.install_file(
        "icon.svg",
        "usr/share/icons/hicolor/scalable/apps",
        name="ladybug.svg",
    )
