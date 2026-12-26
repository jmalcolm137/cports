# GitLab smart-HTTP advert responses are blocked here; use the tags API
url = "https://gitlab.gnome.org/api/v4/projects/World%2Fapostrophe/repository/tags?per_page=100"
pattern = r'"name"\s*:\s*"v([^"]+)"'
group = 1
