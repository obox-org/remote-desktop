# 远程桌面 (Remote Desktop for obox)

仅限 **Windows** 使用的 `obox` 微前端扩展，支持通过系统 `mstsc.exe` 一键连接远程桌面，并使用 `obox.db` 本地 SQLite3 数据库将连接配置自动持久化到扩展目录。

## 功能特性

- **Windows 原生 `mstsc.exe` 集成**：支持完整 RDP 参数（主机、端口、域、用户名、密码、全屏/窗口、分辨率与缩放、多屏/跨屏、色深、音频与麦克风、剪贴板/驱动器/打印机/COM/智能卡重定向、体验优化、身份验证/CredSSP、RD 网关、启动程序及自定义 `.rdp` 行）。
- **卡片列表管理**：展示连接名称、描述与简易连接信息，卡片上不展示密码；点击卡片直接启动连接，支持查看详情（密码默认遮罩）、修改和带弹窗确认的删除操作。
- **本地 SQLite3 存储**：首次调用自动在扩展目录（`~/obox/extensions/remote-desktop.chenzhi/remote-desktop.db`）创建 SQLite3 数据库。

## 安装方式

1. 前往 [Releases](https://github.com/obox-org/remote-desktop/releases) 下载 `remote-desktop.chenzhi-1.0.0-win32.oix`。
2. 在 Windows 版 `obox` 的「扩展管理」中选择「从 `.oix` 安装」即可立即使用。

## 本地打包 `.oix`

```bash
python3 scripts/build_oix.py
```
