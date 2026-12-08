import json
import base64
import subprocess

from datetime import datetime


TASK_NAME = "Changpei Auto Sign"


class TaskManagerError(RuntimeError):
    pass


def run_powershell(script):
    prefix = """
$ErrorActionPreference = 'Stop'
[Console]::OutputEncoding = New-Object System.Text.UTF8Encoding($false)
$ProgressPreference = 'SilentlyContinue'
"""

    encoded = base64.b64encode(
        (prefix + script).encode("utf-16-le")
    ).decode("ascii")

    try:
        result = subprocess.run(
            [
                "powershell.exe",
                "-NoProfile",
                "-NonInteractive",
                "-EncodedCommand",
                encoded,
            ],
            capture_output=True,
            encoding="utf-8",
            errors="replace",
            creationflags=subprocess.CREATE_NO_WINDOW,
            timeout=30,
        )

    except subprocess.TimeoutExpired as exc:
        raise TaskManagerError(
            "Windows task scheduler timed out."
        ) from exc

    if result.returncode != 0:
        raise TaskManagerError(
            result.stderr.strip()
            or "Task scheduler operation failed."
        )

    return result.stdout.strip()


def get_task_status():
    script = r"""
$task = Get-ScheduledTask `
    -TaskName 'Changpei Auto Sign' `
    -TaskPath '\' `
    -ErrorAction SilentlyContinue

if ($null -eq $task) {
    @{ exists = $false } | ConvertTo-Json -Compress
    exit
}

$info = Get-ScheduledTaskInfo `
    -TaskName 'Changpei Auto Sign' `
    -TaskPath '\'

$trigger = @($task.Triggers)[0]

$daily = (
    @($task.Triggers).Count -eq 1 -and
    $trigger.CimClass.CimClassName -eq 'MSFT_TaskDailyTrigger' -and
    $trigger.DaysInterval -eq 1
)

$time = ''

if ($daily) {
    $time = ([DateTimeOffset]::Parse(
        $trigger.StartBoundary
    )).ToLocalTime().ToString('HH:mm')
}

$interval = 5

if ($task.Settings.RestartInterval) {
    $interval = [int][System.Xml.XmlConvert]::ToTimeSpan(
        $task.Settings.RestartInterval
    ).TotalMinutes
}

@{
    exists = $true
    supported_trigger = $daily
    enabled = [bool]$task.Settings.Enabled
    state = $task.State.ToString()
    time = $time
    wake = [bool]$task.Settings.WakeToRun
    catch_up = [bool]$task.Settings.StartWhenAvailable
    battery = (
        -not $task.Settings.DisallowStartIfOnBatteries -and
        -not $task.Settings.StopIfGoingOnBatteries
    )
    retry_count = [int]$task.Settings.RestartCount
    retry_interval = $interval
    last_run = $info.LastRunTime.ToString('yyyy-MM-dd HH:mm:ss')
    next_run = $info.NextRunTime.ToString('yyyy-MM-dd HH:mm:ss')
    last_result = [long]$info.LastTaskResult
    missed_runs = [int]$info.NumberOfMissedRuns
} | ConvertTo-Json -Compress
"""

    return json.loads(run_powershell(script))


def update_task(config):
    datetime.strptime(config["time"], "%H:%M")

    retry_count = int(config["retry_count"])
    retry_interval = int(config["retry_interval"])

    if not 0 <= retry_count <= 10:
        raise ValueError("Invalid retry count.")

    if not 1 <= retry_interval <= 60:
        raise ValueError("Invalid retry interval.")

    payload = {
        "enabled": bool(config["enabled"]),
        "time": config["time"],
        "wake": bool(config["wake"]),
        "catch_up": bool(config["catch_up"]),
        "battery": bool(config["battery"]),
        "retry_count": retry_count,
        "retry_interval": retry_interval,
    }

    encoded = base64.b64encode(
        json.dumps(payload).encode("utf-8")
    ).decode("ascii")

    script = f"""
$config = [Text.Encoding]::UTF8.GetString(
    [Convert]::FromBase64String('{encoded}')
) | ConvertFrom-Json
""" + r"""
$task = Get-ScheduledTask `
    -TaskName 'Changpei Auto Sign' `
    -TaskPath '\'

if ($task.State.ToString() -eq 'Running') {
    throw 'Task is running. Please try again later.'
}

$triggers = @($task.Triggers)

if (
    $triggers.Count -ne 1 -or
    $triggers[0].CimClass.CimClassName -ne 'MSFT_TaskDailyTrigger' -or
    $triggers[0].DaysInterval -ne 1
) {
    throw 'Unsupported task trigger. No changes made.'
}

$trigger = $triggers[0]
$settings = $task.Settings

$oldTime = ([DateTimeOffset]::Parse(
    $trigger.StartBoundary
)).ToLocalTime().ToString('HH:mm')

if ($oldTime -ne $config.time) {
    $parts = $config.time.Split(':')

    $next = (Get-Date).Date.AddHours(
        [int]$parts[0]
    ).AddMinutes(
        [int]$parts[1]
    )

    if ($next -le (Get-Date)) {
        $next = $next.AddDays(1)
    }

    $trigger.StartBoundary = (
        [DateTimeOffset]$next
    ).ToString('yyyy-MM-ddTHH:mm:sszzz')
}

$settings.Enabled = [bool]$config.enabled
$settings.WakeToRun = [bool]$config.wake
$settings.StartWhenAvailable = [bool]$config.catch_up

$settings.DisallowStartIfOnBatteries = (
    -not [bool]$config.battery
)

$settings.StopIfGoingOnBatteries = (
    -not [bool]$config.battery
)

$settings.RestartCount = [int]$config.retry_count

$settings.RestartInterval = (
    'PT' + [string]$config.retry_interval + 'M'
)

Set-ScheduledTask `
    -TaskName 'Changpei Auto Sign' `
    -TaskPath '\' `
    -Trigger $trigger `
    -Settings $settings | Out-Null

Write-Output 'OK'
"""

    run_powershell(script)

    return get_task_status()


if __name__ == "__main__":
    print(
        json.dumps(
            get_task_status(),
            ensure_ascii=False,
            indent=2,
        )
    )