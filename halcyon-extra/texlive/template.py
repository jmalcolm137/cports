pkgname = "texlive"
pkgver = "2026.0"
pkgrel = 0
archs = ["x86_64"]
hostmakedepends = [
    "perl",
    "pkgconf",
]
makedepends = [
    "libpng-devel",
    "zlib-ng-compat-devel",
]
pkgdesc = "Minimal TeX Live with pdfTeX"
license = "GPL-2.0-or-later AND LGPL-2.1-or-later"
url = "https://tug.org/texlive"
source = [
    "https://github.com/TeX-Live/texlive-source/archive/f26cc5ed05a1f784d1e694fe5b9cfc3ce992c03d.tar.gz",
    "https://mirror.ctan.org/systems/texlive/tlnet/archive/plain.tar.xz",
    "https://mirror.ctan.org/systems/texlive/tlnet/archive/etex.tar.xz",
    "https://mirror.ctan.org/systems/texlive/tlnet/archive/tex-ini-files.tar.xz",
    "https://mirror.ctan.org/systems/texlive/tlnet/archive/hyphen-base.tar.xz",
    "https://mirror.ctan.org/systems/texlive/tlnet/archive/cm.tar.xz",
    "https://mirror.ctan.org/systems/texlive/tlnet/archive/amsfonts.tar.xz",
    "https://mirror.ctan.org/systems/texlive/tlnet/archive/knuth-lib.tar.xz",
    "https://mirror.ctan.org/systems/texlive/tlnet/archive/pdftex.tar.xz",
]
source_paths = [
    ".",
    "plain",
    "etex",
    "tex-ini-files",
    "hyphen-base",
    "cm",
    "amsfonts",
    "knuth-lib",
    "pdftex",
]
sha256 = [
    "34d0a84101893a26bf1a2805e7b545b40faa3da3c84b5ac6d15f35fb707ca697",
    "7fb50b0fe6f5fb9e63e5147804fa27853dc1d9f2319921404730447b201cde9f",
    "f4792b640008ccc637a4d0cbaab2d90b58cfc96f7f73c3d9b02f2f4481cc59e3",
    "d42eae30f6636140f32330c773f89cc16a6fd28607fe747be629ce71706b99f5",
    "fe8136043cf4f3a9b2750066e031fee12e0a2d15724aa484abd0b4ca1fbf6f8b",
    "ebedd3dc7ece433d366d848ea8bd9cd2642a0f49c000c46a2ed1dde5b1cebc1c",
    "8fa7a956504020982f0eeace49c2dc65ba7d19f178403030474d85c5709582b1",
    "47f476f35cb04419e7d12667ac6e1a656f5bb2a9496821030490fc132ad85f5b",
    "c40b19fcbceef8a2927de40790256b62390cdada330a68685fb5bbe6c36161e5",
]
# TeX Live has intentional signed overflow behaviour
hardening = ["!int"]
# only building the needed engine and data, not the full TeX Live suite
options = ["!check", "!cross"]

_disabled = [
    "autosp", "axodraw2", "devnag", "lacheck", "m-tx", "pmx", "ps2eps",
    "t1utils", "texdoctk", "tpic2pdftex", "vlna", "xml2pmx", "xpdfopen",
    "afm2pl", "bibtex-x", "chktex", "cjkutils", "detex", "dtl", "dvi2tty",
    "dvidvi", "dviljk", "dviout-util", "dvipdfm-x", "dvipng", "dvipos",
    "dvipsk", "dvisvgm", "gregorio", "gsftopk", "lcdf-typetools",
    "makeindexk", "makejvf", "mendexk", "musixtnt", "ps2pk", "psutils",
    "seetexk", "tex4htk", "ttf2pk2", "ttfdump", "upmendex", "xdvik",
    "xdvipsk", "texlive", "linked-scripts", "xindy",
]

_engines = [
    "tex", "etex", "uptex", "euptex", "aleph", "hitex", "luatex",
    "luajittex", "luahbtex", "luajithbtex", "mp", "pmp", "upmp",
    "texprof", "xetex", "mf", "mflua", "mfluajit",
]


def configure(self):
    self.do("mkdir", "-p", "build")
    args = [
        "../configure",
        "--prefix=/usr",
        "--sysconfdir=/etc",
        "--datarootdir=/usr/share",
        "--datadir=/usr/share",
        "--mandir=/usr/share/man",
        "--disable-native-texlive-build",
        "--disable-multiplatform",
        "--disable-all-pkgs",
        "--enable-web2c",
        "--enable-pdftex",
        "--without-x",
        "--enable-missing",
        "--disable-synctex",
        "--disable-web-progs",
        "--disable-dump-share",
        "--with-system-zlib",
        "--with-system-libpng",
        "--with-zlib-includes=/usr/include",
        "--with-zlib-libdir=/usr/lib",
        "--with-libpng-includes=/usr/include",
        "--with-libpng-libdir=/usr/lib",
    ]
    for p in _disabled:
        args.append(f"--disable-{p}")
    for p in _engines:
        args.append(f"--disable-{p}")
    self.do(*args, wrksrc="build", env={"ax_cv_c_float_words_bigendian": "no"})


def build(self):
    self.do(
        "make",
        f"-j{self.make_jobs}",
        wrksrc="build",
        env={"ax_cv_c_float_words_bigendian": "no"},
    )

    stage = "texmf-stage"
    texmf = f"{stage}/usr/share/texmf-dist"
    self.do("sh", "-c", f"rm -rf {stage}")
    self.do("mkdir", "-p", f"{texmf}/tex", f"{texmf}/fonts", f"{texmf}/web2c")
    for d in ["plain", "etex", "tex-ini-files", "hyphen-base"]:
        self.do("cp", "-a", f"{d}/tex/.", f"{texmf}/tex/")
    self.do("cp", "-a", "etex/fonts/.", f"{texmf}/fonts/")
    self.do("cp", "-a", "pdftex/texmf-dist/.", f"{texmf}/")
    self.do("cp", "-a", "cm/fonts/.", f"{texmf}/fonts/")
    for d in ["amsfonts", "knuth-lib"]:
        self.do("cp", "-a", f"{d}/fonts/.", f"{texmf}/fonts/")
        self.do("cp", "-a", f"{d}/tex/.", f"{texmf}/tex/")
    self.do("cp", "-a", "texk/kpathsea/texmf.cnf", f"{texmf}/web2c/texmf.cnf")
    self.do("rm", "-f", f"{texmf}/tex/generic/config/language.def")
    mapdir = f"{texmf}/fonts/map/dvips/amsfonts"
    outmap = f"{mapdir}/pdftex.map"
    self.do("sh", "-c", f"cat {mapdir}/cm.map {mapdir}/cmextra.map "
            f"{mapdir}/cyrillic.map {mapdir}/euler.map "
            f"{mapdir}/latxfont.map {mapdir}/symbols.map "
            f"{texmf}/fonts/map/dvips/dummy-space/dummy-space.map > {outmap}")
    fmt_dir = f"{texmf}/web2c/pdftex"
    self.do("mkdir", "-p", fmt_dir)
    env = {
        "HOME": "/tmp",
        "TEXMFCNF": str(self.chroot_cwd / texmf / "web2c"),
        "TEXMFROOT": str(self.chroot_cwd / stage / "usr/share"),
        "TEXMFSYSVAR": str(self.chroot_cwd / texmf),
    }
    pdftex = str(self.chroot_cwd / "build/texk/web2c/pdftex")
    self.do(
        pdftex,
        "-ini",
        "-interaction=nonstopmode",
        "-halt-on-error",
        "-jobname=pdftex",
        "-progname=pdftex",
        "*pdfetex.ini",
        wrksrc=fmt_dir,
        env=env,
    )
    self.do("cp", "pdftex.fmt", "tex.fmt", wrksrc=fmt_dir)


def install(self):
    self.install_bin("build/texk/web2c/pdftex")
    self.install_bin("build/texk/kpathsea/kpsewhich")
    self.install_link("usr/bin/tex", "pdftex")
    self.install_files("texmf-stage/usr/share/texmf-dist", "usr/share")
