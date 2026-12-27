# Reverse: 1999 Global archive · 3.9.0

《重返未来：1999》原作及游戏素材著作权归深蓝互动（Bluepoch Co., Ltd.）所有。
© Bluepoch Co., Ltd. All rights reserved. Third-party rights remain with their respective owners.
本项目为非官方资料整理，不收录音效或音乐。此声明不另行授予素材再分发许可。
Unofficial archive. Sound effects and music are excluded. No additional rights are granted.

This unofficial collection contains 20,554 reviewed files from the Windows Global client 3.9.0. Directory conventions follow [Yu-Misaka/Reverse1999-OST](https://github.com/Yu-Misaka/Reverse1999-OST). The game assets were sourced locally.

## Download and verify

Open Releases and select v3.9.0. Each ZIP can be opened independently. Keep each volume in its own directory while checking its contents. Every volume contains a copy of NOTICE.txt and its own SHA256SUMS. Preserve the original relative paths if you combine verified files.

| Directory | Language | Files | Unpacked bytes | ZIP files |
|---|---|---:|---:|---:|
| Origin | en | 590 | 300,798,582 | 1 |
| Decoded | en | 9,716 | 331,850,880 | 1 |
| Text | multilingual | 4,465 | 212,864,447 | 1 |
| Image | shared | 4,583 | 9,375,302,677 | 8 |
| Live2D | shared | 1,200 | 2,817,720,163 | 3 |

Use [manifest.tsv](manifest.tsv) to find the ZIP for a specific path. [volumes.json](volumes.json) lists archive sizes and hashes. Verify downloaded ZIPs against [ARCHIVES.sha256](ARCHIVES.sha256) before unpacking. The complete [SHA256SUMS](SHA256SUMS) covers the original asset paths.

From the directory containing ARCHIVES.sha256 and the downloaded ZIP files, run the following command with GNU coreutils.

```sh
sha256sum --check --ignore-missing ARCHIVES.sha256
```

Then run `sha256sum --check SHA256SUMS` inside each freshly unpacked volume. In PowerShell, `Get-FileHash -Algorithm SHA256` computes a file hash for comparison.

## Coverage

English speech comes from complete banks selected by Wwise language, voice routing, one-to-one event links and English lip-sync records. Each selected track was decoded, checked against its timing and exported as a mono LAME V6 MP3. Listening checks were by sample. Uncertain banks, mixed banks, external streams, music and sound effects were excluded. The two optional English voice packs were absent.

Story JSON retains the client’s original data structure. Dialogue fields include Simplified Chinese, Traditional Chinese, English, Korean and Japanese, with gaps by entry. Group files reused by different story IDs are retained. Audio IDs in the scripts have no verified one-to-one mapping to these tracks. Test scenes are excluded.

Live2D contains original Cubism MOC3 components with their renderer-linked PNG textures. Keep each folder together. No standalone model3.json, motions, physics or expression files are provided. These components cannot be loaded as complete animations on their own.

Images are lossless PNG exports of decoded game textures. Pure fills, a placeholder and repeated copies were omitted. Some scene references have no matching image in this set.

The archive covers one local installation. Optional content that was absent from that installation is outside this release.
