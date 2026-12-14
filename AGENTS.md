# Agent rules for the Halcyon cports tree

## M1: Halcyon musl always uses the latest stable mimalloc

The Halcyon libc is the `main/musl` template on the `halcyon` branch — the
musl the `halcyon-core`/`halcyon-extra` packages build and run against. It
must always use the latest **stable** mimalloc release, never an older one.

Before building, updating or refreshing musl:

1. Read `https://api.github.com/repos/microsoft/mimalloc/releases/latest` and
   take `tag_name` without the leading `v` (for example `v3.7.2` → `3.7.2`).
   Pre-releases are not stable and are not used.
2. Set `_mimalloc_ver` in `main/musl/template.py`, update the mimalloc
   `sha256` from
   `https://github.com/microsoft/mimalloc/archive/refs/tags/v<ver>.tar.gz`,
   and bump `pkgrel`.
3. Rebase the Halcyon libc integration on the new release:
   `patches/mimalloc-3-libc.patch`, `patches/0002-malloc-tls-aux.patch`,
   `files/mimalloc.c`, `files/mimalloc-verify-syms.sh`. Drop integration
   patches upstream made obsolete (the calloc errno patch is unnecessary from
   3.7 on). Do not fall back to a 2.x mimalloc.
4. Verify every `main/musl/patches/*.patch` applies to the musl snapshot and
   the mimalloc tarball, and that the integration compiles and passes the
   symbol check (`make MALLOC_DIR=external EXTRA_OBJ=…mimalloc.o`, which runs
   `mimalloc-verify-syms.sh`).

An upstream cports refresh must never leave musl on an older mimalloc. When
merging `upstream/master`, resolve `main/musl` in favour of the Halcyon
integration and rebase it onto upstream's current musl base. The 2026-12
refresh silently moved it from 3.6.1 to 2.5.5; it is now on 3.7.2.
