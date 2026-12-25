# Upstream publishes release tags such as v0.1 and pre-release tags such as
# v0.1-rc2.
url = "https://api.github.com/repos/AOMediaCodec/SVT-AV2/tags?per_page=100"
pattern = r'"name"\s*:\s*"v([0-9][^"]*)"'

# normalize APK pre-release separators for comparison against git tag versions
pkgver = self.template.pkgver.replace("_", ".")
