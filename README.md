
<div align="center">

<img width="100%" src="https://capsule-render.vercel.app/api?type=waving&color=0:a18cd1,100:e8b8d8&height=200&section=header&text=Changpei%20Auto%20Sign&fontSize=45&fontColor=ffffff&fontAlignY=38&desc=Daily%20Check-in%20Automation&descAlignY=60&descSize=17" />

# 🌷 长佩文学自动签到

<img src="https://img.shields.io/badge/Python-3.13-3776AB?style=flat-square&logo=python&logoColor=white" />
<img src="https://img.shields.io/badge/Playwright-Browser-45ba63?style=flat-square&logo=playwright" />
<img src="https://img.shields.io/badge/Platform-Windows-0078D4?style=flat-square&logo=windows" />
<img src="https://img.shields.io/badge/Version-v1.1.0-a18cd1?style=flat-square" />
<img src="https://img.shields.io/badge/Status-Working-e8b8d8?style=flat-square" />

<p><i>妈妈再也不会担心我的补签卡不够用啦~</i></p>

<p>每天凌晨自动签到，把快乐留给看文的时间 ♡</p>

[项目介绍](#-项目介绍--about) ·
[一键安装](#-一键安装--easy-setup) ·
[手动安装](#-快速开始--quick-start) ·
[自动签到配置](#-定时任务--automation) ·
[常见问题](#-常见问题--faq)

</div>

---

## 🌸 项目介绍 · About

一个基于 Python + Playwright 实现的长佩文学每日自动签到工具。

通过 Microsoft Edge 浏览器模拟正常的网页签到操作，利用持久化浏览器会话保存登录状态，并结合 Windows 任务计划程序，实现每日自动签到。

只需首次手动登录，后续即可在登录状态有效时自动运行，无需每天打开网页，也无需手动抓取 Cookie 或 Token。

适合和我一样喜欢看文、却总是忘记签到的长佩读者。

> GitHub 仅用于托管项目代码，签到程序实际运行在你自己的电脑上。

## ✨ 功能特性 · Features

| 功能 | 说明 |
| --- | --- |
| 📅 每日自动签到 | 默认每天北京时间 00:01 执行 |
| 🔐 持久化登录 | 首次手动登录，后续复用浏览器会话 |
| 🔄 会话刷新 | 等待网页自动处理登录会话刷新 |
| 🌙 后台运行 | 支持 Headless 无头浏览器模式 |
| 🛡️ 重复签到保护 | 已签到时自动跳过 |
| ✅ 二次验证 | 签到后重新查询服务器记录 |
| 📊 签到统计 | 连续、累计及本月签到天数 |
| 💌 桌面通知 | 签到成功或失败时发送 Windows 通知 |
| 🔁 失败重试 | 每隔 5 分钟重试，最多 3 次 |
| 💤 睡眠唤醒 | 支持 Windows 定时任务唤醒配置 |
| 📝 日志记录 | 按日期保存本地运行日志 |
| 🧹 日志清理 | 自动清理超过保留期限的浏览器日志 |
| 🔒 隐私保护 | 登录会话及个人凭证仅保存在本地 |
| 📦 一键安装 | 双击 setup.bat 即可进入自动部署流程 |
| 🌍 时区转换 | 根据安装时的本地时区推荐签到时间 |

## 💻 技术栈 · Tech Stack

| 技术 | 用途 |
| --- | --- |
| Python | 核心程序开发 |
| Playwright | 浏览器自动化 |
| Microsoft Edge | 网页签到与登录会话管理 |
| Winotify | Windows 桌面通知 |
| Windows Task Scheduler | 定时运行、唤醒与失败重试 |
| Requests | 旧版 HTTP API 实现 |
| Python-dotenv | 旧版环境变量管理 |

## 📁 项目结构 · Structure

```text
changpei-auto-sign/
├── setup.bat           # 双击安装入口
├── setup.ps1           # 一键安装与部署脚本
├── browser_sign.py     # 浏览器自动签到主程序
├── login.py            # 首次登录及登录状态恢复
├── notifier.py         # Windows 桌面通知模块
├── run.py              # 旧版 Requests 签到程序
├── requirements.txt    # Python 依赖
├── .env.example        # 旧版环境变量配置示例
├── .gitignore          # Git 忽略规则
├── LICENSE             # MIT 开源许可证
├── README.md           # 项目使用说明
│
├── browser_profile/    # 本地浏览器登录会话
├── logs/               # 本地运行日志
├── .venv/              # Python 虚拟环境
└── .env                # 旧版登录凭证（可选）
```

其中 `browser_profile/`、`logs/`、`.venv/` 和 `.env`
均为本地文件，不应上传至 GitHub。

## 🌷 一键安装 · Easy Setup

> 从 v1.1.0 开始，支持双击安装与自动部署！

不熟悉命令行？没关系！

现在只需要双击安装脚本，按照提示完成登录，
就可以轻松配置每日自动签到啦~

### 📦 安装前准备

请确保电脑已安装：

- Windows 10 / 11
- [Python](https://www.python.org/downloads/)（推荐 3.13）
- [Microsoft Edge](https://www.microsoft.com/edge)

安装 Python 时，请勾选 Add Python to PATH。

### 🚀 安装步骤

1. 前往 [Releases](https://github.com/erximou-cmyk/changpei-auto-sign/releases/latest) 下载最新版本源码。
2. 将压缩包解压到固定目录。
3. 确认脚本内容可信后，双击 `setup.bat`。
4. 按照提示在 Edge 浏览器中登录长佩文学。
5. 登录完成后，返回安装窗口按 Enter。
6. 设置每日签到时间，直接回车使用推荐时间。
7. 等待安装完成。

### ✨ 安装脚本会自动完成什么？

| 步骤 | 安装内容 |
| --- | --- |
| 01 | 检查 Python、Edge 及项目文件 |
| 02 | 创建或复用 Python 虚拟环境 |
| 03 | 安装项目所需依赖 |
| 04 | 引导登录或复用已有登录会话 |
| 05 | 验证账号登录及签到状态 |
| 06 | 配置 Windows 每日自动签到任务 |
| 07 | 显示安装结果及下次运行时间 |

### ⚙️ 默认自动签到配置

- 推荐签到时间：北京时间 00:01
- 自动转换为安装时的电脑本地时间
- 支持自定义每日签到时间
- 签到失败后每隔 5 分钟重试，最多 3 次
- 支持 Windows 睡眠唤醒配置
- 错过任务后补执行
- 自动清理过期浏览器日志
- 签到成功与失败桌面通知

> [!TIP]
> 已经安装过旧版本的用户也可以运行安装脚本。
> 脚本支持复用已有虚拟环境及登录会话，
> 并在覆盖已有定时任务之前征求用户确认。

> [!IMPORTANT]
> 请不要在安装完成后随意移动或删除项目目录，
> 否则 Windows 定时任务可能无法找到程序。
> 如果需要更换目录，请重新运行安装脚本。
> 采用夏令时的地区可能需要重新调整签到时间。

> [!NOTE]
> 如果定时任务注册时提示权限不足，
> 可以尝试以管理员身份运行安装脚本，
> 但请保持使用同一个 Windows 用户。
> 电脑完全关机或用户注销后，任务可能无法运行。

安装完成后，就可以安心看文啦 ♡

如果你希望手动配置项目，
也可以继续阅读下方的快速开始教程。

---

## 🚀 快速开始 · Quick Start

### 0. 环境准备

请确保电脑已安装：

- Windows 10 或 Windows 11
- Python（推荐 3.13）
- Microsoft Edge 浏览器
- Git

相关软件下载：

- [Python](https://www.python.org/downloads/)
- [Git](https://git-scm.com/downloads)
- [Microsoft Edge](https://www.microsoft.com/edge)

本项目目前主要针对 Windows 环境开发和测试。

### 1. 下载项目

打开 Windows PowerShell，执行：

```powershell
git clone https://github.com/erximou-cmyk/changpei-auto-sign.git

cd changpei-auto-sign
```

也可以在 GitHub 页面点击 `Code → Download ZIP`，
解压后进入项目目录。

### 2. 创建虚拟环境并安装依赖

```powershell
python -m venv .venv

.\.venv\Scripts\python.exe -m pip install --upgrade pip

.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

本项目直接使用电脑中已安装的 Microsoft Edge，
通常不需要额外下载 Chromium 浏览器。

### 3. 首次登录长佩文学

```powershell
.\.venv\Scripts\python.exe login.py
```

程序会自动打开 Microsoft Edge 浏览器。

1. 在网页中登录自己的长佩文学账号。
2. 按照网页提示完成必要的登录验证。
3. 确认可以正常进入签到页面。
4. 返回 PowerShell，按 Enter 结束登录程序。

登录状态将保存在本地 `browser_profile/` 目录中。

> [!IMPORTANT]
> 请勿分享或上传 browser_profile 目录。
> 该目录可能包含个人账号登录会话。
> 浏览器版本的签到程序无需配置 .env 文件。

### 4. 测试登录状态

```powershell
.\.venv\Scripts\python.exe browser_sign.py --check-only
```

程序将查询当前签到状态，但不会执行签到。

正常情况下，可以看到类似以下输出：

```text
[INFO] 长佩文学浏览器自动签到程序启动
[INFO] 正在打开签到页面
[INFO] 连续签到：127 天
[INFO] 累计签到：247 天
[INFO] 本月签到：5 天
[INFO] 今日已经签到，无需重复签到
[INFO] 本次任务结束
```

以上签到天数仅为示例。

### 5. 执行自动签到

可视化浏览器模式：

```powershell
.\.venv\Scripts\python.exe browser_sign.py
```

后台无头浏览器模式：

```powershell
.\.venv\Scripts\python.exe browser_sign.py --headless
```

推荐在日常自动签到时使用后台模式。

### 6. 测试桌面通知

```powershell
.\.venv\Scripts\python.exe notifier.py
```

如果 Windows 正常弹出签到通知，
说明通知模块可以独立运行。

此命令仅发送测试通知，不会执行实际签到。

## ⚙️ 定时任务 · Automation

通过 Windows 任务计划程序，
实现每天凌晨自动运行，无需手动打开签到程序。

### 1. 一键配置定时任务

在项目根目录打开 PowerShell。

如遇权限不足，请使用管理员身份运行。

复制并执行以下完整命令：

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

> [!NOTE]
> 如果已经存在同名任务，上述命令会更新该任务。
> 请使用完成浏览器登录的同一个 Windows 用户配置任务。

### 2. 默认任务配置

| 配置项 | 默认设置 |
| --- | --- |
| 任务名称 | Changpei Auto Sign |
| 执行时间 | 每日 00:01（电脑本地时间） |
| 签到日期判断 | UTC+8 北京时间 |
| 浏览器模式 | Headless |
| 睡眠唤醒 | 启用 |
| 错过任务后补执行 | 启用 |
| 失败重试次数 | 3 次 |
| 重试间隔 | 5 分钟 |
| 单次运行时限 | 5 分钟 |
| 重复任务 | 忽略新实例 |
| 日志保留期限 | 最近 30 个自然日 |

> [!IMPORTANT]
> Windows 定时任务使用电脑本地时区。
> 如果你不在 UTC+8 时区，请调整执行时间，
> 确保运行时北京时间已经进入新的一天。

### 3. 手动测试定时任务

```powershell
Start-ScheduledTask -TaskName "Changpei Auto Sign"
```

等待任务运行结束后，查看执行结果：

```powershell
Get-ScheduledTaskInfo -TaskName "Changpei Auto Sign"
```

其中：

- LastTaskResult 为 0：任务正常结束。
- LastTaskResult 为 1：签到程序执行失败。
- NextRunTime：下一次计划执行时间。

如果任务尚未结束，请稍后重新查询。

### 4. 检查睡眠唤醒

```powershell
powercfg /waketimers
```

睡眠唤醒功能取决于电脑硬件、
Windows 电源管理及唤醒计时器设置。

电脑完全关机时，本项目无法自行启动电脑。
当前任务使用交互式用户登录方式，
注销 Windows 账号后也可能无法正常运行。

### 5. 停止或删除定时任务

暂停自动签到：

```powershell
Disable-ScheduledTask -TaskName "Changpei Auto Sign"
```

恢复自动签到：

```powershell
Enable-ScheduledTask -TaskName "Changpei Auto Sign"
```

彻底删除定时任务：

```powershell
Unregister-ScheduledTask `
    -TaskName "Changpei Auto Sign" `
    -Confirm:$false
```

删除定时任务不会删除项目文件。

## 💌 桌面通知 · Notification

### 签到成功

```text
长佩文学签到成功

连续签到：127 天
累计签到：247 天
本月签到：5 天
```

### 签到失败

```text
长佩文学签到失败

错误类型：RuntimeError
计划任务将按配置尝试重试，请留意日志。
```

通知功能具有独立的异常处理机制，
即使通知模块发生异常，也不会影响核心签到结果。

如果当天已经签到，程序会正常结束，
不会重复发送签到成功通知。

实际通知显示及声音受 Windows 通知设置影响。

## 📝 运行日志 · Logs

浏览器签到日志默认保存在：

```text
logs/browser-YYYY-MM-DD.log
```

查看当天日志：

```powershell
Get-Content (
    "logs\browser-" +
    (Get-Date).ToUniversalTime().AddHours(8).ToString("yyyy-MM-dd") +
    ".log"
) -Tail 50
```

签到日志示例：

```text
[INFO] 长佩文学浏览器自动签到程序启动
[INFO] 正在打开签到页面
[INFO] 今日尚未签到，开始执行签到
[INFO] 页面显示已签到，正在验证服务器记录
[INFO] 签到成功，服务器验证通过
[INFO] 连续签到：127 天
[INFO] 累计签到：247 天
[INFO] 本月签到：5 天
[INFO] 本次任务结束
```

程序默认保留最近 30 个自然日的浏览器日志，
避免长期运行后日志文件不断积累。

## 🌱 常见问题 · FAQ

### Q1：需要每天重新登录吗？

不需要。

程序使用持久化浏览器会话保存登录状态。
只要登录状态仍然有效，就可以继续自动签到。

但平台登录会话可能过期，无法保证永久有效。

### Q2：登录失效了怎么办？

重新运行登录程序：

```powershell
.\.venv\Scripts\python.exe login.py
```

完成手动登录后，再测试签到状态。

```powershell
.\.venv\Scripts\python.exe browser_sign.py --check-only
```

### Q3：出现滑块或其他验证码怎么办？

请使用可视化浏览器模式，
按照网站提示手动完成验证。

本项目不提供验证码绕过功能。

### Q4：电脑睡眠后还能签到吗？

已支持 Windows 睡眠唤醒配置。

但能否实际唤醒取决于电脑硬件和电源设置，
建议自行测试。

完全关机时无法运行。

### Q5：今天已经手动签到，还会重复签到吗？

不会。

程序会先查询当天的签到记录，
如果已经签到，则直接结束任务。

### Q6：一定要安装 Docker 吗？

不需要。

本项目使用 Python 和 Microsoft Edge，
无需 Docker、WSL 或额外服务器。

### Q7：需要抓取 Cookie 或 Token 吗？

新版浏览器签到程序不需要。

仓库保留的 run.py 是早期 Requests 实现，
仅作为历史版本参考，不推荐日常使用。

### Q8：为什么没有收到桌面通知？

可能的原因包括：

- 当天已经签到，没有执行新的签到操作。
- Windows 通知功能被关闭。
- 系统开启了勿扰模式。
- Windows 用户处于非交互式登录状态。
- 通知模块发生异常。

可以运行 notifier.py 独立测试，
并查看 logs 目录中的运行日志。

### Q9：换电脑后怎么办？

重新下载项目并安装依赖，
运行 login.py 完成登录，
然后重新配置 Windows 定时任务即可。

不建议直接复制或分享旧电脑的登录会话。

### Q10：GitHub 更新后如何升级？

进入本地项目目录，执行：

```powershell
git pull

.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

如果新版修改了定时任务配置，
请根据最新文档重新配置任务。

## 🗺️ 开发进度 · Roadmap

### 已实现 · Completed

- [x] 长佩文学签到状态查询
- [x] Playwright 浏览器自动签到
- [x] Microsoft Edge 持久化登录
- [x] Headless 后台运行
- [x] 重复签到保护
- [x] 签到结果二次验证
- [x] 连续、累计及本月签到统计
- [x] Windows 定时任务
- [x] 首次实际自动签到验证
- [x] 睡眠唤醒配置
- [x] 失败自动重试配置
- [x] 成功与失败桌面通知模块
- [x] 通知异常隔离
- [x] 日志自动清理
- [x] 本地登录会话隐私保护
- [x] GitHub 项目公开
- [x] 一键安装与部署脚本
- [x] BAT 双击安装入口
- [x] 自动环境检测与依赖安装
- [x] 已有登录会话复用
- [x] 自动登录状态验证
- [x] 北京时间与本地时间转换
- [x] 自定义每日签到时间
- [x] 已有定时任务保护
- [x] Windows PowerShell 5.1 中文编码兼容

### 待验证 · Testing

- [ ] 全新电脑完整安装测试
- [ ] 实际睡眠唤醒测试
- [ ] 实际失败自动重试测试
- [ ] 定时任务触发桌面通知测试
- [ ] 长期登录稳定性测试

### 后续计划 · Coming Soon

- [ ] 紫粉色主题桌面客户端
- [ ] 可视化签到日历
- [ ] 连续签到数据展示
- [ ] 图形化定时任务管理
- [ ] 一键签到与重新登录
- [ ] 可视化日志查看
- [ ] 系统托盘后台运行
- [ ] 更多操作系统支持

## 🔒 隐私与安全 · Privacy

本项目不需要将个人账号密码、
Cookie 或 Token 提交至 GitHub。

登录状态及运行日志保存在用户自己的电脑上。

请勿公开以下文件或目录：

- browser_profile/
- .env
- storage_state.json
- session_storage.json
- logs/

如果需要反馈问题，请先检查日志及截图，
避免暴露个人账号信息或登录凭证。

## ⚠️ 免责声明 · Disclaimer

本项目仅供个人学习与自动化技术研究使用，
与长佩文学官方无关。

请遵守平台相关规定，
仅在获得授权的个人账号上合理使用。

平台页面、登录机制及签到规则可能发生变化，
本项目不保证长期可用，
也不保证在所有设备上成功运行。

## 💗 关于作者 · Author

一个喜欢看文、又总是忘记签到的普通读者。

因为不想再消耗珍贵的补签卡，
于是有了这个小小的自动签到项目。

如果这个项目刚好帮到了你，
欢迎点亮右上角的 Star ⭐

也欢迎通过 Issues 提出建议或反馈问题。

---

<div align="center">

<p>愿我们喜欢的故事永远有下一章。</p>

<p>愿我们的连续签到永远不断更。</p>

Made with ♡ by <a href="https://github.com/erximou-cmyk">erximou-cmyk</a>

<img width="100%" src="https://capsule-render.vercel.app/api?type=waving&color=0:a18cd1,100:e8b8d8&height=100&section=footer" />

</div>
