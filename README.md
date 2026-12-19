# onoff

**Filename-based functionality toggler** (`on` / `off`) built on **`bash-shlib`** (`cliboot`).

Supports mounting and unmounting filesystem images by filename extension (`.ext2`/`.ext3`/`.ext4`, `.btrfs`, `.xfs`, `.sq*`, `.dwarfs`/`.dw`, `.erofs`, `.iso`, `.udf`, `.ntfs`, `.fat*`, `.exfat`, etc.), with:

- Optional `.ovl` / `.overlay` read-write overlayfs (`-O`/`--overlay-in`, `-t`/`--use-rotmp`, `-r`/`--read-only`)
- Userspace FUSE mode (`-f`/`--fuse`) for images (`dwarfs`, `squashfuse`, `fuseiso`, `fuse2fs`, `ntfs-3g`, `mount.exfat-fuse`, `fusefat`, `erofsfuse`) and overlays (`fuse-overlayfs`)
- UID/GID mapping via an intermediate bind idmap overlay (`-u`/`--map-uid`, `-g`/`--map-gid`, `-b`/`--map-both`, or `bindfs` under `-f`)

## Build & Install

```bash
sudo apt install meson ninja-build asciidoctor gettext bash-shlib
meson setup build
ninja -C build
sudo meson install -C build
```

## Usage

```bash
on  [OPTION]... FILE...
off [OPTION]... FILE...
onoff-img [OPTION]... (on|off) IMAGE...
```

## License

Copyright (C) 2026 Lenik (谢继雷) <onoff@bodz.net> — **AGPL-3.0-or-later**. See `LICENSE`.
