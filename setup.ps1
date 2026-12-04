
# Changpei Auto Sign - 一键安装与部署
# Made with love by erximou-cmyk

$ErrorActionPreference = "Stop"

$Project = $PSScriptRoot
$TaskName = "Changpei Auto Sign"
$Python = Join-Path $Project ".venv\Scripts\python.exe"

Set-Location $Project

function Write-Step {
    param([string]$Message)
    Write-Host ""
    Write-Host $Message -ForegroundColor Magenta
}

function Write-Success {
    param([string]$Message)
    Write-Host "[OK] $Message" -ForegroundColor Green
}

function Invoke-Checked {
    param(
        [string]$Executable,
        [string[]]$Arguments
    )

    & $Executable @Arguments

    if ($LASTEXITCODE -ne 0) {
        throw "命令执行失败，退出码：$LASTEXITCODE"
    }
}

Clear-Host

Write-Host "============================================" -ForegroundColor Magenta
Write-Host "          Changpei Auto Sign v1.0.0" -ForegroundColor Magenta
Write-Host "             长佩文学自动签到" -ForegroundColor Magenta
Write-Host "============================================" -ForegroundColor Magenta
Write-Host ""
Write-Host "妈妈再也不会担心我的补签卡不够用啦~"
Write-Host ""

try {

    # 1. 检查运行环境

    Write-Step "[1/7] 检查运行环境"

    $RequiredFiles = @(
        "login.py",
        "browser_sign.py",
        "notifier.py",
        "requirements.txt"
    )

    foreach ($File in $RequiredFiles) {
        if (-not (Test-Path (Join-Path $Project $File))) {
            throw "缺少项目文件：$File"
        }
    }

    Write-Success "项目文件检查通过"

    $PythonCommand = Get-Command python -ErrorAction SilentlyContinue

    if (-not (Test-Path $Python)) {
        if (-not $PythonCommand) {
            throw "未检测到 Python，请先安装 Python 并添加到 PATH。"
        }

        Invoke-Checked "python" @("--version")
    }

    $EdgePaths = @(
        "${env:ProgramFiles(x86)}\Microsoft\Edge\Application\msedge.exe",
        "$env:ProgramFiles\Microsoft\Edge\Application\msedge.exe",
        "$env:LOCALAPPDATA\Microsoft\Edge\Application\msedge.exe"
    )

    $EdgeFound = $false

    foreach ($EdgePath in $EdgePaths) {
        if (Test-Path $EdgePath) {
            $EdgeFound = $true
            break
        }
    }

    if (-not $EdgeFound) {
        throw "未在常见安装路径检测到 Microsoft Edge。"
    }

    Write-Success "Microsoft Edge 检查通过"

    # 2. 创建虚拟环境

    Write-Step "[2/7] 创建 Python 虚拟环境"

    if (Test-Path $Python) {
        Write-Success "已有虚拟环境，直接复用"
    }
    else {
        Invoke-Checked "python" @("-m", "venv", ".venv")
        Write-Success "虚拟环境创建完成"
    }

    Invoke-Checked $Python @("--version")

    # 3. 安装依赖

    Write-Step "[3/7] 安装项目依赖"

    Invoke-Checked $Python @(
        "-m", "pip", "install",
        "--upgrade", "pip"
    )

    Invoke-Checked $Python @(
        "-m", "pip", "install",
        "-r", "requirements.txt"
    )

    Write-Success "项目依赖安装完成"

    # 4. 登录长佩文学

    Write-Step "[4/7] 登录长佩文学"

    $Profile = Join-Path $Project "browser_profile"
    $NeedLogin = $true

    if (Test-Path $Profile) {
        Write-Host "检测到已有浏览器会话。"

        $Reuse = Read-Host "是否尝试复用已有登录状态？[Y/n]"

        if ($Reuse -notmatch "^[Nn]$") {
            $NeedLogin = $false
        }
    }

    if ($NeedLogin) {
        Write-Host "请在打开的 Edge 浏览器中登录长佩文学。"
        Write-Host "确认能够正常进入签到页面后，返回终端按 Enter。"

        Invoke-Checked $Python @("login.py")
    }

    # 5. 验证登录状态

    Write-Step "[5/7] 验证登录状态"

    & $Python "browser_sign.py" "--headless" "--check-only"

    if ($LASTEXITCODE -ne 0) {
        Write-Host "登录状态验证失败，请重新登录。" -ForegroundColor Yellow

        Invoke-Checked $Python @("login.py")

        Invoke-Checked $Python @(
            "browser_sign.py",
            "--headless",
            "--check-only"
        )
    }

    Write-Success "登录状态验证通过"

    # 6. 配置 Windows 定时任务

    Write-Step "[6/7] 配置每日自动签到"

    $BeijingZone = [TimeZoneInfo]::FindSystemTimeZoneById(
        "China Standard Time"
    )

    $BeijingNow = [TimeZoneInfo]::ConvertTimeFromUtc(
        [DateTime]::UtcNow,
        $BeijingZone
    )

    $BeijingTarget = $BeijingNow.Date.AddMinutes(1)

    if ($BeijingTarget -le $BeijingNow) {
        $BeijingTarget = $BeijingTarget.AddDays(1)
    }

    $LocalTarget = [TimeZoneInfo]::ConvertTime(
        $BeijingTarget,
        $BeijingZone,
        [TimeZoneInfo]::Local
    )

    $DefaultTime = $LocalTarget.ToString("HH:mm")

    Write-Host "推荐执行时间：$DefaultTime（电脑本地时间）"
    Write-Host "对应北京时间 00:01。"

    $InputTime = Read-Host "请输入每日执行时间 HH:mm，直接回车使用推荐时间"

    if ([string]::IsNullOrWhiteSpace($InputTime)) {
        $InputTime = $DefaultTime
    }

    if ($InputTime -notmatch "^([01]\d|2[0-3]):[0-5]\d$") {
        throw "时间格式错误，请使用 HH:mm，例如 00:01。"
    }

    $ExistingTask = Get-ScheduledTask `
        -TaskName $TaskName `
        -TaskPath "\" `
        -ErrorAction SilentlyContinue

    if ($ExistingTask) {
        Write-Host "检测到已有同名定时任务。" -ForegroundColor Yellow

        $Replace = Read-Host "是否更新现有任务？[y/N]"

        if ($Replace -notmatch "^[Yy]$") {
            Write-Host "已保留原定时任务。"
            Write-Host "安装与登录验证已完成。"
            exit 0
        }
    }

    $Action = New-ScheduledTaskAction `
        -Execute $Python `
        -Argument "browser_sign.py --headless" `
        -WorkingDirectory $Project

    $Trigger = New-ScheduledTaskTrigger `
        -Daily `
        -At $InputTime

    $Settings = New-ScheduledTaskSettingsSet `
        -WakeToRun `
        -StartWhenAvailable `
        -AllowStartIfOnBatteries `
        -DontStopIfGoingOnBatteries `
        -RestartCount 3 `
        -RestartInterval (New-TimeSpan -Minutes 5) `
        -ExecutionTimeLimit (New-TimeSpan -Minutes 5) `
        -MultipleInstances IgnoreNew

    $Principal = New-ScheduledTaskPrincipal `
        -UserId ([System.Security.Principal.WindowsIdentity]::GetCurrent().Name) `
        -LogonType Interactive `
        -RunLevel Limited

    Register-ScheduledTask `
        -TaskName $TaskName `
        -TaskPath "\" `
        -Action $Action `
        -Trigger $Trigger `
        -Settings $Settings `
        -Principal $Principal `
        -Description "长佩文学每日自动签到" `
        -Force | Out-Null

    Write-Success "每日自动签到任务配置完成"

    # 7. 显示安装结果

    Write-Step "[7/7] 安装完成"

    $TaskInfo = Get-ScheduledTaskInfo `
        -TaskName $TaskName `
        -TaskPath "\"

    Write-Host ""
    Write-Host "============================================" -ForegroundColor Green
    Write-Host "              安装成功！" -ForegroundColor Green
    Write-Host "============================================" -ForegroundColor Green
    Write-Host ""
    Write-Host "任务名称：$TaskName"
    Write-Host "执行时间：每日 $InputTime（本地时间）"
    Write-Host "下次运行：$($TaskInfo.NextRunTime)"
    Write-Host "失败重试：每隔 5 分钟，最多 3 次"
    Write-Host "睡眠唤醒：已配置"
    Write-Host "日志目录：$Project\logs"
    Write-Host ""
    Write-Host "请保持 Windows 用户处于登录状态。"
    Write-Host "电脑完全关机时无法自动签到。"
    Write-Host ""
    Write-Host "愿我们喜欢的故事永远有下一章。"
    Write-Host "愿我们的连续签到永远不断更。"
    Write-Host ""
    Write-Host "Made with love by erximou-cmyk" -ForegroundColor Magenta

    exit 0
}
catch {
    Write-Host ""
    Write-Host "============================================" -ForegroundColor Red
    Write-Host "安装未能完成" -ForegroundColor Red
    Write-Host "============================================" -ForegroundColor Red
    Write-Host $_.Exception.Message -ForegroundColor Red
    Write-Host ""
    Write-Host "请检查 Python、网络连接、Edge 及运行权限。"
    Write-Host "已有文件和登录会话不会被主动删除。"

    exit 1
}
