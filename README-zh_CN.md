# onoff

基于 **`bash-shlib`**（`cliboot`）的**按文件名切换功能**（`on` / `off`）命令行工具。

按文件扩展名自动挂载与卸载文件系统镜像（支持 `.ext2`/`.ext3`/`.ext4`、`.btrfs`、`.xfs`、`.sq*`、`.dwarfs`/`.dw`、`.erofs`、`.iso`、`.udf`、`.ntfs`、`.fat*`、`.exfat` 等），并提供：

- 可选的 `.ovl` / `.overlay` 可写叠加层挂载（`-O`/`--overlay-in`、`-t`/`--use-rotmp`、`-r`/`--read-only`）
- 用户态 FUSE 模式（`-f`/`--fuse`），支持 `dwarfs`、`squashfuse`、`fuseiso`、`fuse2fs`、`ntfs-3g`、`mount.exfat-fuse`、`fusefat`、`erofsfuse` 与 `fuse-overlayfs`
- 通过中间 bind idmap 叠加层映射 UID/GID（`-u`/`--map-uid`、`-g`/`--map-gid`、`-b`/`--map-both`，在 `-f` 模式下支持 `bindfs`）

## 构建与安装

```bash
sudo apt install meson ninja-build asciidoctor gettext bash-shlib
meson setup build
ninja -C build
sudo meson install -C build
```

## 用法

```bash
on  [选项]... 文件...
off [选项]... 文件...
onoff-img [选项]... (on|off) 镜像...
```

## 许可证

Copyright (C) 2026 Lenik (谢继雷) <onoff@bodz.net> — **AGPL-3.0-or-later**。详见 `LICENSE`。
