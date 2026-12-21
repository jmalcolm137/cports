# Upstream publishes release candidates as git tags such as v0.1-rc2.
# The v0.1-rc2 snapshot is not tagged yet, so the template pins its commit.
url = "https://api.github.com/repos/AOMediaCodec/SVT-AV2/tags?per_page=100"
pattern = r'"name"\s*:\s*"v([0-9][^"]*)"'

# normalize APK pre-release separators for comparison against git tag versions
pkgver = self.template.pkgver.replace("_", ".")
