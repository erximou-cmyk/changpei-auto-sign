<div align="center">

<img width="100%" src="https://capsule-render.vercel.app/api?type=waving&color=0:a18cd1,100:e8b8d8&height=200&section=header&text=Changpei%20Auto%20Sign&fontSize=45&fontColor=ffffff&fontAlignY=38&desc=Daily%20Check-in%20Automation&descAlignY=60&descSize=17" />

# 🌷 长佩文学自动签到

<img src="https://img.shields.io/badge/Version-v1.2.0--dev-a18cd1?style=flat-square" />
<img src="https://img.shields.io/badge/Platform-Windows%2010%2F11-0078D4?style=flat-square&logo=windows" />
<img src="https://img.shields.io/badge/Automation-Playwright-45ba63?style=flat-square&logo=playwright" />
<img src="https://img.shields.io/badge/License-MIT-e8b8d8?style=flat-square" />

<p><i>妈妈再也不会担心我的补签卡不够用啦~</i></p>
<p>每天自动签到，把快乐留给看文的时间 ♡</p>

[项目介绍](#-项目介绍--about) ·
[Windows 桌面版](#-windows-桌面版--desktop-app) ·
[源码安装](#-源码安装--source-setup) ·
[定时任务](#-定时任务--automation) ·
[常见问题](#-常见问题--faq)

</div>

---

## 🌸 项目介绍 · About

一个基于 Python + Playwright 实现的长佩文学每日自动签到工具，并提供 Windows 桌面客户端。

程序通过 Microsoft Edge 浏览器执行网页签到，使用持久化浏览器会话保存登录状态，并结合 Windows 任务计划程序实现每日自动签到。首次使用需要在浏览器中手动登录；登录状态有效时，后续任务可以复用本地会话。

v1.2.0-dev 增加了桌面便签、签到日历、主题设置、任务状态查看与设置、系统托盘和开机启动选项，并提供独立 EXE 及 Inno Setup 安装包。

> GitHub 仅用于托管项目代码和发布文件。签到程序运行在用户自己的 Windows 电脑上。

## ✨ 功能特性 · Features

| 功能 | 说明 |
| --- | --- |
| 📅 每日自动签到 | 通过 Windows 任务计划程序定时执行 |
| 🔐 持久化登录 | 首次手动登录，后续复用本地 Edge 浏览器会话 |
| 🌙 后台运行 | 支持 Headless 无头浏览器模式 |
| 🛡️ 重复签到保护 | 已签到时自动跳过 |
| ✅ 签到状态验证 | 查询服务器签到记录并输出结构化结果 |
| 📊 签到统计 | 展示连续、累计及本月签到天数 |
| 💌 桌面通知 | 签到成功或失败时发送 Windows 通知 |
| 🔁 失败重试 | Windows 任务计划程序可配置失败重试 |
| 💤 睡眠唤醒 | 支持 Windows 任务计划程序唤醒设置 |
| 📝 日志记录 | 按日期保存浏览器运行日志 |
| 🧹 日志清理 | 自动清理超过保留期限的浏览器日志 |
| 🪟 桌面便签 | 在桌面显示签到状态和签到日历 |
| 🎨 多款主题 | 提供多套桌面及设置窗口主题 |
| ⚙️ 任务管理 | 查看已有签到任务状态并调整支持的任务设置 |
| 🧷 系统托盘 | 支持从系统托盘访问桌面程序 |
| 🚀 开机启动选项 | 可由用户主动选择是否随 Windows 启动桌面便签 |
| 📦 独立程序 | 提供 Windows EXE 发行包，不需要用户单独安装 Python |
| 🔒 隐私保护 | 浏览器登录会话及个人运行数据保存在本地 |

> **版本说明：** 当前仓库处于 v1.2.0-dev 发布准备阶段。桌面客户端、EXE 打包及安装包已在开发者电脑完成运行测试。全新用户首次创建定时任务、卸载时任务清理等行为仍需进一步验证，正式发布前会补充测试结果。

## 🪟 Windows 桌面版 · Desktop App

v1.2.0-dev 提供两种 Windows 发行包：

| 下载文件 | 适合人群 | 使用方式 |
| --- | --- | --- |
| `ChangpeiAutoSign-v1.2.0-Setup.exe` | 普通用户（推荐） | 运行安装程序，按向导完成安装 |
| `ChangpeiAutoSign-v1.2.0-Portable.zip` | 希望免安装运行的用户 | 解压后运行 `ChangpeiAutoSign.exe` |

**下载入口：** [GitHub Releases](https://github.com/erximou-cmyk/changpei-auto-sign/releases)

> Release 尚未发布前，上述页面可能没有 v1.2.0 安装文件。请以 Releases 页面实际提供的附件为准。

### 桌面客户端功能

- 桌面小日历：查看今日签到状态及月度签到日期。
- 签到数据：查看连续签到、累计签到和本月签到统计。
- 主题设置：选择内置桌面主题。
- 任务设置：查看已有 `Changpei Auto Sign` 计划任务状态，并调整程序支持的设置。
- 系统托盘：隐藏桌面便签后可从托盘重新打开或退出程序。
- 开机启动：可在程序菜单中主动启用或关闭当前 Windows 用户的桌面便签自启动。

### 安装版使用步骤

1. 从 [GitHub Releases](https://github.com/erximou-cmyk/changpei-auto-sign/releases) 下载 `ChangpeiAutoSign-v1.2.0-Setup.exe`。
2. 双击运行安装程序，选择安装位置及快捷方式选项。
3. 安装完成后启动“长佩文学自动签到”。
4. 首次使用时，根据程序提示完成长佩账号登录及签到状态检查。
5. 在任务管理设置中查看现有计划任务状态。

### 便携版使用步骤

1. 下载 `ChangpeiAutoSign-v1.2.0-Portable.zip`。
2. 将 ZIP 解压到一个固定目录。
3. 运行解压目录中的 `ChangpeiAutoSign.exe`。

便携版同样需要 Windows 及可用的 Microsoft Edge 浏览器。不要只复制主 EXE；`_internal` 目录和 `ChangpeiWorker.exe` 必须与主程序一起保留。

### 运行环境与用户数据

- 支持环境：Windows 10 / Windows 11 64 位。
- 浏览器：需要安装 Microsoft Edge，程序通过 Edge 通道启动浏览器。
- 安装版和便携版均使用当前 Windows 用户的数据目录保存运行数据，默认位于 `%LOCALAPPDATA%\ChangpeiAutoSign`。
- 用户数据目录可能包含浏览器登录会话、日志和配置。不要将其上传至 GitHub 或分享给他人。
- 卸载程序时，请勿手动删除用户数据目录，除非你确认不再需要其中的登录状态和记录。

### 定时任务的重要说明

桌面客户端的任务管理界面用于读取和调整已有的 `Changpei Auto Sign` 计划任务。**当前版本尚未完成全新 Windows 用户首次创建计划任务的完整验证。** 如果任务状态显示不存在，不要假设自动签到已经启用；请等待后续版本说明或按照项目更新后的操作指引完成配置。

开机启动选项控制的是桌面便签程序，不等同于 Windows 定时签到任务。关闭桌面便签不代表自动签到任务已关闭。

---

## 🧰 源码安装 · Source Setup

源码安装适合开发者、希望自行运行 Python 脚本的用户，以及需要检查或修改程序的用户。

### 环境准备

请确保电脑已安装：

- Windows 10 或 Windows 11
- Python（推荐 3.13）
- Microsoft Edge
- Git（如果通过 `git clone` 获取项目）

相关软件下载：

- [Python](https://www.python.org/downloads/)
- [Git](https://git-scm.com/downloads)
- [Microsoft Edge](https://www.microsoft.com/edge)

### 1. 下载项目

```powershell
git clone https://github.com/erximou-cmyk/changpei-auto-sign.git

cd changpei-auto-sign
```

也可以在 GitHub 页面点击 `Code → Download ZIP`，解压后进入项目目录。

### 2. 创建虚拟环境并安装依赖

```powershell
python -m venv .venv

.\.venv\Scripts\python.exe -m pip install --upgrade pip

.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

如果需要运行桌面 GUI，还需要安装 GUI 依赖：

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements-gui.txt
```

### 3. 首次登录长佩文学

```powershell
.\.venv\Scripts\python.exe login.py
```

程序会打开 Microsoft Edge：

1. 在网页中登录自己的长佩文学账号。
2. 按照网页提示完成必要的登录验证。
3. 确认可以正常进入签到页面。
4. 返回 PowerShell，按 Enter 结束登录程序。

源码模式下，浏览器会话使用项目配置的本地数据路径。请勿分享或上传浏览器 Profile。

### 4. 测试签到状态

```powershell
.\.venv\Scripts\python.exe browser_sign.py --check-only
```

程序将查询当前签到状态，但不会执行签到。正常情况下，日志会显示连续签到、累计签到、本月签到及今日是否已经签到等信息。具体天数以账号实际记录为准。

### 5. 执行签到

可视化浏览器模式：

```powershell
.\.venv\Scripts\python.exe browser_sign.py
```

后台无头浏览器模式：

```powershell
.\.venv\Scripts\python.exe browser_sign.py --headless
```

### 6. 启动桌面客户端（源码模式）

安装 `requirements-gui.txt` 后执行：

```powershell
.\.venv\Scripts\python.exe desktop_widget.py
```

---

## ⚙️ 定时任务 · Automation

项目使用 Windows 任务计划程序实现每日自动签到。任务执行时间使用 Windows 本地时区；签到日期判断使用北京时间（UTC+8）。

### 已有任务的查看与管理

桌面客户端可以读取已有的 `Changpei Auto Sign` 任务状态，并在支持的范围内调整任务配置。若任务不存在，桌面端不会凭空证明自动签到已经启用。

### 源码用户手动创建任务

如果你使用源码运行，并希望自行创建每日任务，可以在项目根目录的 PowerShell 中执行以下命令。执行前请确认已经完成浏览器登录，并确认任务名称没有与其他用途冲突。

```powershell
$project = (Get-Location).Path

$python = Join-Path $project ".venv\Scripts\python.exe"

$action = New-ScheduledTaskAction `
    -Execute $python `
    -Argument "browser_sign.py --headless" `
    -WorkingDirectory $project

$trigger = New-ScheduledTaskTrigger `
    -Daily `
    -At "00:01"

$settings = New-ScheduledTaskSettingsSet `
    -WakeToRun `
    -StartWhenAvailable `
    -AllowStartIfOnBatteries `
    -DontStopIfGoingOnBatteries `
    -RestartCount 3 `
    -RestartInterval (New-TimeSpan -Minutes 5) `
    -ExecutionTimeLimit (New-TimeSpan -Minutes 5) `
    -MultipleInstances IgnoreNew

$principal = New-ScheduledTaskPrincipal `
    -UserId ([System.Security.Principal.WindowsIdentity]::GetCurrent().Name) `
    -LogonType Interactive `
    -RunLevel Limited

Register-ScheduledTask `
    -TaskName "Changpei Auto Sign" `
    -Action $action `
    -Trigger $trigger `
    -Settings $settings `
    -Principal $principal `
    -Description "长佩文学每日自动签到" `
    -Force
```

> 请使用完成浏览器登录的同一个 Windows 用户创建任务。上述命令会以当前目录作为项目目录，因此不要随意移动项目文件夹；移动后需要更新任务路径。

### 默认任务配置示例

| 配置项 | 示例设置 |
| --- | --- |
| 任务名称 | Changpei Auto Sign |
| 执行时间 | 每日 00:01（电脑本地时间） |
| 签到日期判断 | UTC+8 北京时间 |
| 浏览器模式 | Headless |
| 睡眠唤醒 | 启用（受硬件和系统设置影响） |
| 错过任务后补执行 | 启用 |
| 失败重试次数 | 3 次 |
| 重试间隔 | 5 分钟 |
| 单次运行时限 | 5 分钟 |
| 重复任务 | 忽略新实例 |

### 手动测试任务

```powershell
Start-ScheduledTask -TaskName "Changpei Auto Sign"

Get-ScheduledTaskInfo -TaskName "Changpei Auto Sign"
```

- `LastTaskResult` 为 `0`：任务进程正常结束。
- `NextRunTime`：下一次计划执行时间。
- 如果任务仍在运行，请稍后重新查询。

### 暂停、恢复或删除任务

暂停：

```powershell
Disable-ScheduledTask -TaskName "Changpei Auto Sign"
```

恢复：

```powershell
Enable-ScheduledTask -TaskName "Changpei Auto Sign"
```

删除：

```powershell
Unregister-ScheduledTask `
    -TaskName "Changpei Auto Sign" `
    -Confirm:$false
```

删除计划任务不会删除项目文件或用户数据。

> Windows 睡眠唤醒取决于电脑硬件、电源管理和唤醒计时器设置。电脑完全关机时无法执行；使用交互式登录方式的任务在用户注销后也可能无法运行。

## 💌 桌面通知 · Notification

签到成功或失败时，程序可以发送 Windows 桌面通知。通知是否显示及是否播放声音，还受 Windows 通知设置、勿扰模式和用户登录状态影响。

如果当天已经签到，程序会跳过重复签到，不会把“已经签到”误报为一次新的签到成功。

## 📝 运行日志 · Logs

浏览器签到程序按日期记录日志。源码模式下，日志位于项目配置的 `logs/` 目录；打包桌面版使用当前 Windows 用户的数据目录。

日志可能包含账号运行状态及错误信息。反馈问题前请检查并遮盖个人账号信息，不要直接公开整个用户数据目录。

## 🌱 常见问题 · FAQ

### Q1：需要每天重新登录吗？

不需要。程序使用持久化浏览器会话保存登录状态。只要登录状态仍然有效，就可以继续自动签到；平台会话可能过期，无法保证永久有效。

### Q2：登录失效了怎么办？

源码用户可以重新运行：

```powershell
.\.venv\Scripts\python.exe login.py
```

完成登录后，再运行签到状态检查。桌面版请使用程序提供的登录入口（如当前发行版本提供）重新登录。

### Q3：出现滑块或其他验证码怎么办？

请使用可视化浏览器模式，按照网站提示手动完成验证。本项目不提供验证码绕过功能。

### Q4：电脑睡眠后还能签到吗？

任务计划程序支持配置睡眠唤醒，但能否实际唤醒取决于电脑硬件和 Windows 电源设置。建议在自己的设备上测试。完全关机时无法运行。

### Q5：今天已经手动签到，还会重复签到吗？

不会。程序会先查询当天的签到记录；如果已经签到，则直接结束任务。

### Q6：一定要安装 Docker 吗？

不需要。本项目使用 Python、Playwright 和 Microsoft Edge，无需 Docker、WSL 或额外服务器。

### Q7：需要抓取 Cookie 或 Token 吗？

浏览器签到程序不需要手动抓取 Cookie 或 Token。仓库保留的 `run.py` 是早期 Requests 实现，仅供历史参考，不推荐作为日常运行方式。

### Q8：为什么没有收到桌面通知？

可能的原因包括：

- 当天已经签到，没有执行新的签到操作。
- Windows 通知功能被关闭或开启了勿扰模式。
- Windows 用户处于非交互式登录状态。
- 通知模块发生异常。

请查看当天运行日志，排查具体原因。

### Q9：换电脑后怎么办？

重新安装程序，在新电脑上登录自己的长佩账号，并重新配置自动签到任务。不建议直接复制或分享旧电脑的浏览器登录会话。

### Q10：GitHub 更新后如何升级？

桌面版用户请从 Releases 下载新版本安装包，并按新版本说明升级。源码用户可以在项目目录执行：

```powershell
git pull

.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

如果更新涉及 GUI 依赖，再执行：

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements-gui.txt
```

升级前建议备份本地用户数据和浏览器登录会话。

## 🗺️ 开发进度 · Roadmap

### 已实现 · Completed

- [x] 长佩文学签到状态查询
- [x] Playwright 浏览器自动签到
- [x] Microsoft Edge 持久化登录
- [x] Headless 后台运行
- [x] 重复签到保护
- [x] 签到结果二次验证
- [x] 连续、累计及本月签到统计
- [x] Windows 定时任务运行支持
- [x] 睡眠唤醒及失败重试配置
- [x] 成功与失败桌面通知模块
- [x] 日志自动清理
- [x] 本地登录会话隐私保护
- [x] Windows 桌面便签与签到日历
- [x] 多款桌面主题
- [x] 任务状态查看与设置界面
- [x] 系统托盘与开机启动选项
- [x] Windows 独立 EXE 打包
- [x] Inno Setup 安装包制作

### 待验证 · Testing

- [ ] 全新 Windows 用户首次创建定时任务
- [ ] 卸载后计划任务及开机启动项的清理行为
- [ ] 不同 Windows 设备上的睡眠唤醒
- [ ] 实际失败重试场景
- [ ] 长期登录稳定性

### 后续计划 · Coming Soon

- [ ] Android APK 版本
- [ ] 更多桌面主题与个性化设置
- [ ] 更完善的首次安装及任务初始化向导
- [ ] 更多操作系统支持

## 🔒 隐私与安全 · Privacy

本项目不要求用户将账号密码、Cookie 或 Token 上传至 GitHub。浏览器登录状态、运行日志及应用配置保存在用户自己的电脑上。

请勿公开或提交以下内容：

- `browser_profile/`
- `.env`
- `storage_state.json`
- `session_storage.json`
- `logs/`
- `%LOCALAPPDATA%\ChangpeiAutoSign` 用户数据目录

如果需要反馈问题，请先检查日志及截图，避免暴露个人账号信息或登录凭证。

## ⚠️ 免责声明 · Disclaimer

本项目仅供个人学习与自动化技术研究使用，与长佩文学官方无关。

请遵守平台相关规定，仅在获得授权的个人账号上合理使用。平台页面、登录机制及签到规则可能发生变化，本项目不保证长期可用，也不保证在所有设备上成功运行。

## 💗 关于作者 · Author

一个喜欢看文、又总是忘记签到的普通读者。

因为不想再消耗珍贵的补签卡，于是有了这个小小的自动签到项目。

如果这个项目刚好帮到了你，欢迎点亮右上角的 Star ⭐

也欢迎通过 Issues 提出建议或反馈问题。

---

<div align="center">

<p>愿我们喜欢的故事永远有下一章。</p>
<p>愿我们的连续签到永远不断更。</p>

Made with ♡ by <a href="https://github.com/erximou-cmyk">erximou-cmyk</a>

<img width="100%" src="https://capsule-render.vercel.app/api?type=waving&color=0:a18cd1,100:e8b8d8&height=100&section=footer" />

</div>
