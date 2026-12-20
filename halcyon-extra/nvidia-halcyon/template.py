pkgname = "nvidia-halcyon"
pkgver = "0.1.0"
pkgrel = 0
archs = ["x86_64"]
build_style = "meta"
depends = [
    "ckms",
    "libva-vdpau-driver",
    "libvdpau",
    "linux-halcyon-devel",
    "nvdriver",
    "nvdriver-ckms",
    "nvidia-egl-gbm",
    "nvidia-egl-wayland",
    "nvidia-egl-x11",
    "nvidia-modprobe",
    "nvidia-persistenced",
    "nvidia-settings",
    "nvidia-xconfig",
    "nvidia580",
    "nvidia580-firmware",
    "nvidia580-libs",
    "nvidia580-opencl",
    "nvtop",
    "vulkan-loader",
    "vulkan-tools",
]
# Satisfy the explicit opt-in overrides required by the NVIDIA userspace
# packages and musl-nvidia so installing this metapackage is sufficient.
provides = [
    "musl-safety-override",
    "nvidia-safety-override",
]
pkgdesc = "NVIDIA GPU support on Halcyon using nvdriver"
license = "custom:meta"
url = "https://halcyon-linux.org"
# no files of its own; all support comes from the dependencies
options = ["!check"]
