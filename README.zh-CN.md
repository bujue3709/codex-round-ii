# Codex Round II

[English](README.md) · **简体中文**

一套受 Codex 箭头启发的 Windows 鼠标主题，基于 Bibata Modern。黑色主体、白色描边和柔和阴影，包含 17 种系统指针与 4 种扩展指针。

![全部 21 种鼠标指针](preview.png)

[下载最新版](https://github.com/bujue3709/codex-round-ii/releases/latest) · [上游 Bibata](https://github.com/ful1e5/Bibata_Cursor)

## 安装与恢复

1. 从 Releases 下载 Windows ZIP，完整解压。
2. 双击 `Apply.cmd`，当前用户的指针方案会切换为 Codex Round II。无需安装 Python。
3. 双击 `Restore.cmd` 可恢复首次安装前的指针设置。恢复后仍会保留主题文件和方案。

脚本将指针和首次备份保存在 `%LOCALAPPDATA%\CodexBibataV2`，修改当前用户的 `HKCU\Control Panel\Cursors`。再次安装不会覆盖首次备份。请保留解压目录中的恢复脚本。

## 指针适配范围

Windows 自动绑定 17 种状态。Pan、Grabbing、Zoom-in 和 Zoom-out 供支持自定义指针的应用单独使用。网页和应用可以覆盖系统指针。

19 种静态指针各含 32、40、48、56、64、80、96 和 128 像素共 8 种尺寸。两种动态指针各含 54 帧，每帧 96 像素，由 Windows 负责缩放。

## 从源码构建

请在虚拟环境中使用 Python 3.11 或更高版本。已在 Windows 上使用 Python 3.14 测试。

```sh
python -m pip install -r requirements.txt
python build.py
```

构建脚本使用本地源码重新生成 `Codex/` 和 `preview.png`，不会更改当前鼠标方案。

## 来源与许可

本项目采用 [GPL v3](LICENSE) 许可证，基于 ful1e5 和贡献者开发的 [Bibata Cursor](https://github.com/ful1e5/Bibata_Cursor/tree/ddb09273cde49faeb6a32282660ff4293f52d6e0)。原始 SVG 素材、配置和许可证位于 `vendor/bibata/`。2026 年 12 月 18 日的改动包括重绘主箭头和备用箭头、调整配色、阴影和点击位置，以及编写 Windows 光标编码和安装脚本。

本项目由社区独立维护，与 OpenAI 或 Bibata 维护团队无隶属关系。
