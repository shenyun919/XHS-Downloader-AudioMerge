# tools 目录说明

音轨合并功能需要 `ffmpeg.exe`，程序按以下顺序查找：

1. `tools\ffmpeg.exe`（本目录，推荐）
2. 程序根目录 `ffmpeg.exe`
3. 系统 PATH 中的 ffmpeg

请自行下载 Windows 版 ffmpeg（https://ffmpeg.org/download.html 或 https://github.com/BtbN/ffmpeg-builds/releases），将 `ffmpeg.exe` 放入本目录即可。

> 出于体积原因（约 100MB，超出 GitHub 单文件限制），本仓库不附带 ffmpeg。
> 若不放置 ffmpeg，下载功能不受影响，仅跳过音轨合并。
