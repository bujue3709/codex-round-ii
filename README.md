# Codex Round II

一套受 Codex 箭头启发的 Windows 鼠标主题，基于 Bibata Modern。黑色主体、白色描边和柔和阴影，包含 17 种系统指针与 4 种扩展指针。

![全部 21 种鼠标指针](preview.png)

[下载最新版 · Download](https://github.com/bujue3709/codex-round-ii/releases/latest) · [上游 Bibata](https://github.com/ful1e5/Bibata_Cursor)

## 安装与恢复

1. 从 Releases 下载 Windows ZIP，完整解压。
2. 双击 Apply.cmd，当前用户的指针方案会切换为 Codex Round II。无需安装 Python。
3. 双击 Restore.cmd 可恢复首次安装前的指针设置。恢复后仍会保留主题文件和方案。

脚本将指针和首次备份保存在 `%LOCALAPPDATA%\CodexBibataV2`，修改当前用户的 `HKCU\Control Panel\Cursors`。再次安装不会覆盖首次备份。请保留解压目录中的恢复脚本。

Windows 自动绑定 17 种状态。Pan、Grabbing、Zoom-in 和 Zoom-out 供支持自定义指针的应用单独使用。网页和应用可以覆盖系统指针。

## Windows installation

Extract the Windows ZIP and run Apply.cmd. Run Restore.cmd to return to the settings saved on first install. Both scripts operate on the current account. The theme files remain available after restoration.

The 19 static cursors include 32, 40, 48, 56, 64, 80, 96 and 128 px images. The two animated cursors use 54 frames at 96 px each. Windows handles animation scaling.

## 从源码构建 · Build

Use Python 3.11+ in a virtual environment. Tested with Python 3.14 on Windows.

```sh
python -m pip install -r requirements.txt
python build.py
```

The build regenerates Codex/ and preview.png from local sources. It does not apply the scheme.

## 来源与许可 · Credits

[GPL v3](LICENSE). Based on [Bibata Cursor by ful1e5 and contributors](https://github.com/ful1e5/Bibata_Cursor/tree/ddb09273cde49faeb6a32282660ff4293f52d6e0). Original SVG groups, configuration and license are included in vendor/bibata. Changes on 2026-12-18 include redrawn primary and alternate arrows, palette, shadows, hotspots, Windows encoding and installation scripts.

Independent community project. Unaffiliated with OpenAI or the Bibata maintainers.
