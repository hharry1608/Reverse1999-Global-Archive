# Reverse: 1999 Global archive · 3.9.0

《重返未来：1999》原作及游戏素材著作权归深蓝互动（Bluepoch Co., Ltd.）所有。
© Bluepoch Co., Ltd. All rights reserved. Third-party rights remain with their respective owners.
本项目为非官方资料整理，不收录音效或音乐。此声明不另行授予素材再分发许可。
Unofficial archive. Sound effects and music are excluded. No additional rights are granted.

This unofficial collection contains 20,554 reviewed files from the Windows Global client 3.9.0. Directory conventions follow [Yu-Misaka/Reverse1999-OST](https://github.com/Yu-Misaka/Reverse1999-OST). The game assets were sourced locally.

## 分类浏览 · Browse collections

**[搜索全部分类与在线预览](https://hharry1608.github.io/Reverse1999-Global-Archive/)**　·　**[下载原有 14 个 ZIP 分卷](https://github.com/hharry1608/Reverse1999-Global-Archive/releases/tag/v3.9.0)**

| 分库 | 内容 | 单个素材 | 整包 |
| --- | --- | --- | --- |
| [英语语音 · Voice](https://github.com/hharry1608/Reverse1999-Global-Voice) | 590 个原始 BNK，9,716 条 MP3 | [在线试听](https://hharry1608.github.io/Reverse1999-Global-Archive/#Voice) · [角色](https://github.com/hharry1608/Reverse1999-Global-Voice/tree/main/Decoded/en/Character) · [活动](https://github.com/hharry1608/Reverse1999-Global-Voice/tree/main/Decoded/en/Activity) · [剧情](https://github.com/hharry1608/Reverse1999-Global-Voice/tree/main/Decoded/en/Plot) | [MP3](https://github.com/hharry1608/Reverse1999-Global-Archive/releases/download/v3.9.0/Reverse1999-Global-3.9.0-Decoded-en-001.zip) · [BNK](https://github.com/hharry1608/Reverse1999-Global-Archive/releases/download/v3.9.0/Reverse1999-Global-3.9.0-Origin-en-001.zip) |
| [五语剧情 · Story](https://github.com/hharry1608/Reverse1999-Global-Story) | 2,232 组剧情和步骤，1 份场景索引 | [切换语言阅读](https://hharry1608.github.io/Reverse1999-Global-Archive/#Story) · [按编号查找](https://github.com/hharry1608/Reverse1999-Global-Story/tree/main/Index) | [JSON](https://github.com/hharry1608/Reverse1999-Global-Archive/releases/download/v3.9.0/Reverse1999-Global-3.9.0-Text-multilingual-001.zip) |
| [图片 · Image](https://github.com/hharry1608/Reverse1999-Global-Image) | 4,583 张 PNG | [预览](https://hharry1608.github.io/Reverse1999-Global-Archive/#Image) · [剧情 CG](https://github.com/hharry1608/Reverse1999-Global-Image/tree/main/Image/storybg/story_atcg) · [背景](https://github.com/hharry1608/Reverse1999-Global-Image/tree/main/Image/storybg/story_bg) · [头像](https://github.com/hharry1608/Reverse1999-Global-Image/tree/main/Image/headicon) | [8 卷](https://github.com/hharry1608/Reverse1999-Global-Archive/releases/tag/v3.9.0) |
| [角色模型 · Live2D](https://github.com/hharry1608/Reverse1999-Global-Live2D) | 284 个 MOC3，916 张贴图 | [预览贴图](https://hharry1608.github.io/Reverse1999-Global-Archive/#Live2D) · [模型目录](https://github.com/hharry1608/Reverse1999-Global-Live2D/tree/main/Live2D) | [3 卷](https://github.com/hharry1608/Reverse1999-Global-Archive/releases/tag/v3.9.0) |

- **找单个文件**　先选分类，再按文件名、角色编号或剧情标题搜索。点「下载单个文件」即可保存，也可以在 GitHub 文件页点击 **Download raw file**。剧情含剧透。
- **试听语音**　在语音库打开任一录音目录，点击曲目旁的「播放」。也可在播放器输入 `hero3010` 等编号。原始 BNK 和同组 MP3 可相互查找。
- **查找原始路径**　分库保留文件名和内容。MP3 增加语音包子目录，剧情按 ID 前两位归档。[manifest.tsv](manifest.tsv) 记录 ZIP 内的原路径。各分库的 `catalog.json` 依次列出分库路径、字节数、剧情标题（如有）及分卷名。

Choose a collection, then search for an ID, title or filename. The GitHub Pages viewer plays MP3 clips, displays PNGs and shows dialogue in five languages. For the original bytes, use **Download raw file** on GitHub. The original v3.9.0 release and its checksums remain available below.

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
