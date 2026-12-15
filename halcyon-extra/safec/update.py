# upstream releases are tagged safe-c-vX.Y.Z on GitHub
url = "https://github.com/safe-c-project/safe-c"
pattern_style = "git_forge"
pattern = r"""
    refs/tags/safe-c-v
    ([\d.]+)
    (?:\^\{\})?
    (?=\n)
"""
