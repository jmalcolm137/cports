# Cyberus publishes dated KVM backend releases tagged dev-YYYYMMDD on GitHub.
# The VirtualBox base version is encoded in the kvm-backend-X.Y.Z asset; when
# bumping pkgver, update _vboxver and the source sha256 list in template.py too.
url = "https://api.github.com/repos/cyberus-technology/virtualbox-kvm/releases?per_page=100"
pattern = r'"tag_name"\s*:\s*"dev-(\d{8})"'
single_directory = True
