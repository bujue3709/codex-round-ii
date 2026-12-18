# Codex Round II

**English** · [简体中文](README.zh-CN.md)

Codex Round II is a Windows cursor theme inspired by the Codex pointer and based on Bibata Modern. It pairs black shapes with white outlines and soft shadows.

![Preview of all 21 cursors](preview.png)

[Download the latest release](https://github.com/bujue3709/codex-round-ii/releases/latest) · [Bibata Cursor](https://github.com/ful1e5/Bibata_Cursor)

## Install and restore

1. Download the Windows ZIP from the latest release and extract the entire archive. You can install the theme without Python.
2. Double-click `Apply.cmd` to enable Codex Round II for your Windows account.
3. Keep the extracted folder. Double-click `Restore.cmd` to restore the settings saved before your first installation. The theme stays available for later use.

The scripts store cursor files and the original backup in `%LOCALAPPDATA%\CodexBibataV2` and update `HKCU\Control Panel\Cursors`. Reinstalling preserves the first backup.

## Cursor coverage

Windows uses 17 cursors automatically. You can assign the four extras (Pan, Grabbing, Zoom-in and Zoom-out) in apps that support custom cursors. Apps and websites can override system cursors.

The 19 static cursors include 32, 40, 48, 56, 64, 80, 96 and 128 px images. The two animated cursors use 54 frames at 96 px each. Windows handles animation scaling.

## Build from source

Use Python 3.11+ in a virtual environment. Tested with Python 3.14 on Windows.

```sh
python -m pip install -r requirements.txt
python build.py
```

The build regenerates Codex/ and preview.png from local sources. It does not apply the scheme.

## Credits and license

[GPL v3](LICENSE). Based on [Bibata Cursor by ful1e5 and contributors](https://github.com/ful1e5/Bibata_Cursor/tree/ddb09273cde49faeb6a32282660ff4293f52d6e0). Original SVG groups, configuration and license are included in vendor/bibata. Changes on 2026-12-18 include redrawn primary and alternate arrows, palette, shadows, hotspots, Windows encoding and installation scripts.

Independent community project. Unaffiliated with OpenAI or the Bibata maintainers.
