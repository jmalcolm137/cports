# cports for Halcyon Linux

This repository is the Halcyon Linux package tree. It is based on Chimera
Linux's [cports](https://github.com/chimera-linux/cports) and retains the
upstream `main` and `user` categories alongside Halcyon's additional
`halcyon-core` and `halcyon-extra` categories.

Cports is a collection of source package ports for Chimera. The system has been
written specifically for the distribution using the Python scripting language.

From user standpoint, it works similarly to many distro packaging systems (users
of Void Linux `xbps-src` will most likely find it a little familiar) however it
is not based on any existing system and should not be considered a variant of any.

There are two authoritative documents on the system:

* [`Usage.md`](Usage.md) is the reference for users. It covers usage of `cbuild` and its
  basic and advanced options as well as concepts and requirements.
* [`Packaging.md`](Packaging.md) is the reference manual for packagers. It covers the API of the
  system and guidelines for creating and modifying templates, but not usage.

Most people looking to get involved with the project should read both.

To get started, read [`Usage.md`](Usage.md) first.

## Categories and repositories

Halcyon Linux systems use the regular Chimera repositories together with the
additional Halcyon repositories:

| Category | Repository | Contents |
| --- | --- | --- |
| `main` | `https://repo.chimera-linux.org/current/main` | Upstream Chimera base packages |
| `user` | `https://repo.chimera-linux.org/current/user` | Upstream Chimera user packages |
| `halcyon-core` | `https://repo.halcyon-linux.org/halcyon-core` | Halcyon core packages, repository configuration and base overrides |
| `halcyon-extra` | `https://repo.halcyon-linux.org/halcyon-extra` | Halcyon extra packages and desktop environment additions |

The `halcyon-core` and `halcyon-extra` repositories are served from Cloudflare
R2 at `repo.halcyon-linux.org` and use the APK v3 index (`Packages.adb`). On
Halcyon clients they are configured by:

* `halcyon-repo-core`, which installs
  `/etc/apk/repositories.d/20-halcyon-core.list` and the Halcyon public key at
  `/etc/apk/keys/halcyon-linux.rsa.pub`.
* `halcyon-repo-extra`, which installs
  `/etc/apk/repositories.d/21-halcyon-extra.list`.

Their templates live in `halcyon-core`. See the [`halcyon-core`](halcyon-core/README.md)
and [`halcyon-extra`](halcyon-extra/README.md) category READMEs for building
and publishing those repositories.

## Using cports with Halcyon Linux or Chimera

You might want to test your built packages in an actual Halcyon Linux or
Chimera system. Since `cbuild` creates a regular `apk` repository for you, this
is as simple as adding the repositories in your system.

Consider path to `cports` at `/home/user/cports`. The default repository path
for `cbuild` is the `packages` directory directly in `cports`. This is not
the actual repo yet, as there are multiple categories. The actual repositories
are those that have a directory named like your architecture (e.g. `x86_64`)
with the file `APKINDEX.tar.gz` in them.

Create a file `/etc/apk/repositories.d/00-cports.list`. The file must have
the `.list` extension. Put something like this in there:

```
/home/user/cports/packages/main
/home/user/cports/packages/user
/home/user/cports/packages/halcyon-core
/home/user/cports/packages/halcyon-extra
```

This will give `apk` access to the `main`, `user`, `halcyon-core` and
`halcyon-extra` packages of your local repository. You might want to restrict
this list to only the repositories that you have. The categories enabled for
this tree are listed in `etc/config.ini`.

If you want access to local `-dbg` packages, you will also want to add the `debug`
sub-repositories, e.g. `/home/user/cports/packages/halcyon-core/debug`.

You will also want to drop your signing public key in `/etc/apk/keys`. The key
can be located in `etc/keys` in the `cports` directory, with the `.pub` extension
(do not put in the private key).

### Pinning the repositories

You might also want to pin the local repository. This will effectively make `apk`
prefer your pinned repository even if a newer version is available in remote
repos. This is done by adding a prefix such as `@cports` before the repository
line, e.g. `@cports /home/user/cports/packages/main`. Then you can install things
from the repository like `apk add foo@cports`. If you just `apk add foo`, the
tagged repositories will be ignored.

Note that dependencies of packages from pinned repositories will still be pulled
from unpinned repositories preferentially, but pinned repositories will be used
if necessary. This is not the case for dependencies of packages from unpinned
repositories, which will only ever be pulled from unpinned repositories.

## Publishing Halcyon repositories

The Halcyon categories are published with `publish-repo.sh`:

```
./publish-repo.sh halcyon-core
./publish-repo.sh halcyon-extra
```

See the category READMEs for prerequisites, signing and cache details.

## Bootstrapping installations from repositories

For Halcyon Linux installation and image tooling, see
[halcyon-installer](https://github.com/jmalcolm137/halcyon-installer).

For the upstream Chimera instructions on bootstrapping the system into a target
root as well as some more advanced tooling for e.g. creation of actual images,
check out the [chimera-live](https://github.com/chimera-linux/chimera-live)
repository.
