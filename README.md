
<div align="center">

<img width="100%" src="https://capsule-render.vercel.app/api?type=waving&color=0:a18cd1,100:e8b8d8&height=200&section=header&text=Changpei%20Auto%20Sign&fontSize=45&fontColor=ffffff&fontAlignY=38&desc=Daily%20Check-in%20Automation&descAlignY=60&descSize=17" />

<h1>长佩文学自动签到</h1>

<img src="https://img.shields.io/badge/Python-3.13-3776AB?style=flat-square&logo=python&logoColor=white" />
<img src="https://img.shields.io/badge/Platform-Windows-0078D4?style=flat-square" />
<img src="https://img.shields.io/badge/Status-Testing-A18CD1?style=flat-square" />

<p><i>妈妈再也不会担心我的补签卡不够用啦~</i></p>

</div>

---

## 项目介绍 · About

基于 Python 实现的长佩文学自动签到工具，通过 HTTP API 完成签到状态查询、自动签到及结果验证，结合 Windows 任务计划程序实现每日定时运行。

## 功能特性 · Features

- 每日定时自动签到
- 签到状态查询与重复签到保护
- 连续签到及累计签到天数统计
- 签到结果二次验证
- Windows 睡眠唤醒支持
- 按日期保存本地运行日志
- 使用环境变量管理登录凭证

## 技术栈 · Tech Stack

| 技术 | 用途 |
| --- | --- |
| Python | 核心程序开发 |
| Requests | HTTP 请求与接口交互 |
| Python-dotenv | 环境变量管理 |
| Windows Task Scheduler | 定时任务与睡眠唤醒 |

## 项目结构 · Structure

```text
changpei-auto-sign/
├── run.py              # 自动签到主程序
├── requirements.txt    # 项目依赖
├── .env.example        # 环境变量配置示例
├── .gitignore          # Git 忽略规则
├── README.md           # 项目说明
├── .env                # 本地登录凭证（不上传）
├── .venv/              # Python 虚拟环境（不上传）
└── logs/               # 运行日志（不上传）
```

## 快速开始 · Quick Start

### 1. 克隆项目

```powershell
git clone https://github.com/erximou-cmyk/changpei-auto-sign.git
cd changpei-auto-sign
```

当前仓库为私人仓库，需要相应访问权限。

### 2. 创建虚拟环境并安装依赖

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

### 3. 配置环境变量

```powershell
Copy-Item .env.example .env
notepad .env
```

填写个人登录凭证：

```ini
CP_AUTHORIZATION="Basic YOUR_AUTHORIZATION"
CP_TOKEN="YOUR_TOKEN"
CP_COOKIE="YOUR_COOKIE"
```

> [!IMPORTANT]
> 请妥善保管个人登录凭证，不要将 `.env` 文件上传至 GitHub。

### 4. 测试签到状态

```powershell
.\.venv\Scripts\python.exe run.py --check-only
```

### 5. 执行签到

```powershell
.\.venv\Scripts\python.exe run.py
```

## 定时任务 · Automation

通过 Windows 任务计划程序实现每日自动运行。

| 配置项 | 当前设置 |
| --- | --- |
| 任务名称 | Changpei Auto Sign |
| 执行时间 | 每日 00:01 |
| 签到日期判断 | UTC+8 北京时间 |
| 睡眠唤醒 | WakeToRun |
| 错过任务后补执行 | StartWhenAvailable |
| 日志目录 | logs/ |

> [!NOTE]
> 定时任务使用电脑本地时区，请确保执行时北京时间已进入新的一天。
> 睡眠唤醒取决于电脑硬件及电源配置。
> GitHub 仅用于代码托管，签到任务在本地电脑执行。

## 开发计划 · Roadmap

- [x] 签到接口分析
- [x] 自动签到程序开发
- [x] 签到状态查询测试
- [x] 重复签到保护
- [x] 日志记录
- [x] Windows 定时任务配置
- [x] GitHub 仓库搭建
- [ ] 首次实际自动签到验证
- [ ] 睡眠唤醒测试
- [ ] 一键安装与部署脚本
- [ ] 网络异常自动重试
- [ ] 签到失败通知
- [ ] 登录凭证过期检测

## 免责声明 · Disclaimer

本项目仅供个人学习与自动化技术研究使用，与长佩文学官方无关。请遵守平台相关规定，妥善保管个人账号信息。

---

<div align="center">

Made with ♡ by <a href="https://github.com/erximou-cmyk">erximou-cmyk</a>

</div>
