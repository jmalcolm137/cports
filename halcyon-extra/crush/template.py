pkgname = "crush"
pkgver = "1.2.1"
pkgrel = 0
archs = ["x86_64"]
depends = ["ca-certificates"]
pkgdesc = "Glamorous AI coding agent for the terminal"
license = "custom:crush"
url = "https://github.com/charmbracelet/crush"
source = f"{url}/releases/download/v{pkgver}/crush_{pkgver}_Linux_x86_64.tar.gz"
sha256 = "08ce8cb885c354d0a6585b48e6cfc188229b192efe31547581cd55a3827908f3"
# Prebuilt Go release binary; there is no test suite in the archive and the
# binary is already stripped.
options = ["!check", "!strip"]


def build(self):
    pass


def install(self):
    self.install_file("crush", "usr/bin", mode=0o755)
    self.install_file(
        "completions/crush.bash",
        "usr/share/bash-completion/completions",
        name="crush",
        mode=0o644,
    )
    self.install_file(
        "completions/crush.fish",
        "usr/share/fish/vendor_completions.d",
        name="crush.fish",
        mode=0o644,
    )
    self.install_file(
        "completions/crush.zsh",
        "usr/share/zsh/site-functions",
        name="_crush",
        mode=0o644,
    )
    self.install_file(
        "manpages/crush.1.gz",
        "usr/share/man/man1",
        mode=0o644,
    )
    self.install_license("LICENSE.md")
