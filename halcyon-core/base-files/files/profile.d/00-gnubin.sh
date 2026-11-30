# Login shells source profile.path from /etc/profile; keep the overlay path
# correct even if a custom profile replaces that chain.
if [ -r /etc/profile.path ]; then
    . /etc/profile.path
elif [ -r /usr/share/base-files/profile.path ]; then
    . /usr/share/base-files/profile.path
fi
