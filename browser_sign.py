
import sys
import logging
import argparse
import re
from pathlib import Path
from datetime import datetime, timezone, timedelta

from playwright.sync_api import sync_playwright
from session_lock import session_lock
from sign_result import emit_result, emit_error

# Frozen Windows Worker may inherit a legacy console code page when its
# stdout is redirected to QProcess. Force UTF-8 before configuring logging.
for _stream_name in ("stdout", "stderr"):
    _stream = getattr(sys, _stream_name, None)
    if _stream is not None and hasattr(_stream, "reconfigure"):
        try:
            _stream.reconfigure(encoding="utf-8", errors="replace")
        except (OSError, ValueError):
            pass

# ==================== 基础配置 ====================

from app_paths import PROFILE_DIR, LOG_DIR, ensure_user_data

ensure_user_data()

URL = "https://www.gongzicp.com/user/sign"
BEIJING_TZ = timezone(timedelta(hours=8))
LOG_RETENTION_DAYS = 30

LOG_DIR.mkdir(exist_ok=True)

# ==================== 日志配置 ====================

today = datetime.now(BEIJING_TZ).strftime("%Y-%m-%d")

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[
        logging.FileHandler(
            LOG_DIR / f"browser-{today}.log",
            encoding="utf-8",
        ),
        logging.StreamHandler(sys.stdout),
    ],
)

logger = logging.getLogger(__name__)


# ==================== 日志自动清理 ====================

def cleanup_logs():
    cutoff = (
        datetime.now(BEIJING_TZ).date()
        - timedelta(days=LOG_RETENTION_DAYS - 1)
    )

    for log_file in LOG_DIR.glob("browser-*.log"):
        try:
            log_date = datetime.strptime(
                log_file.stem.removeprefix("browser-"),
                "%Y-%m-%d",
            ).date()

            if log_date < cutoff:
                log_file.unlink()
                logger.info(
                    "已清理过期日志：%s",
                    log_file.name,
                )

        except Exception as exc:
            logger.warning(
                "日志清理失败：%s",
                exc,
            )


# ==================== 安全通知 ====================

def safe_notify(success, data):
    try:
        from notifier import notify_success, notify_failure

        if success:
            notify_success(data)
        else:
            notify_failure(data)

    except Exception as exc:
        logger.warning(
            "通知模块运行失败：%s",
            exc,
        )


# ==================== 接口响应判断 ====================

def is_valid_sign_response(response):
    if "/webapi/user/getSignDate" not in response.url:
        return False

    if response.request.method != "GET":
        return False

    try:
        result = response.json()
        code = result.get("code")

        if code == 9996:
            logger.warning(
                "登录会话需要刷新，等待网页自动处理"
            )
            return False

        return True

    except Exception:
        return False


# ==================== 签到数据处理 ====================

def get_sign_data(response):
    result = response.json()

    if result.get("code") != 200:
        raise RuntimeError(
            f"签到状态查询失败：{result.get('code')}"
        )

    return result["data"]["signData"]


def print_sign_data(sign_data):
    logger.info(
        "连续签到：%s 天",
        sign_data["continuous"],
    )
    logger.info(
        "累计签到：%s 天",
        sign_data["total"],
    )
    logger.info(
        "本月签到：%s 天",
        sign_data["thisMonth"],
    )
    logger.info(
        "本月签到日期：%s",
        sign_data["list"],
    )


# ==================== 签到主程序 ====================

def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--headless", action="store_true")
    parser.add_argument("--check-only", action="store_true")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    logger.info("=" * 45)
    logger.info("长佩文学浏览器自动签到程序启动")

    cleanup_logs()

    try:
        with session_lock(), sync_playwright() as p:
            context = p.chromium.launch_persistent_context(
                user_data_dir=str(PROFILE_DIR),
                channel="msedge",
                headless=args.headless,
                viewport={"width": 1280, "height": 900},
                locale="zh-CN",
                timezone_id="Asia/Shanghai",
            )

            try:
                page = (
                    context.pages[0]
                    if context.pages
                    else context.new_page()
                )

                logger.info("正在打开签到页面")

                # 等待网页返回签到数据
                with page.expect_response(
                    is_valid_sign_response,
                    timeout=60000,
                ) as response_info:
                    page.goto(
                        URL,
                        wait_until="domcontentloaded",
                        timeout=60000,
                    )

                sign_data = get_sign_data(
                    response_info.value
                )

                print_sign_data(sign_data)

                today_day = datetime.now(BEIJING_TZ).day

                # 防止重复签到
                if today_day in sign_data["list"]:
                    if args.json:
                        emit_result(sign_data, "already_signed")
                    logger.info(
                        "今日已经签到，无需重复签到"
                    )
                    return 0

                # 仅查询模式
                if args.check_only:
                    if args.json:
                        emit_result(sign_data, "query")
                    logger.info(
                        "今日尚未签到，仅查询模式"
                    )
                    return 0

                # 定位签到状态及签到按钮
                signed = page.locator(
                    "span.right"
                ).filter(
                    has_text=re.compile(r"^\s*已签到\s*$")
                )

                unsigned = page.get_by_text(
                    "签到",
                    exact=True,
                )

                unsigned.first.wait_for(
                    state="visible",
                    timeout=20000,
                )

                if unsigned.count() != 1:
                    raise RuntimeError(
                        "无法唯一定位签到按钮，请检查网页结构"
                    )

                logger.info(
                    "今日尚未签到，开始执行签到"
                )

                # 点击网页签到按钮
                unsigned.click(timeout=10000)

                # 等待页面显示签到成功
                signed.first.wait_for(
                    state="visible",
                    timeout=30000,
                )

                logger.info(
                    "页面显示已签到，正在验证服务器记录"
                )

                # 刷新页面并验证服务器数据
                with page.expect_response(
                    is_valid_sign_response,
                    timeout=60000,
                ) as verify_info:
                    page.reload(
                        wait_until="domcontentloaded",
                        timeout=60000,
                    )

                verify_data = get_sign_data(
                    verify_info.value
                )

                if today_day not in verify_data["list"]:
                    raise RuntimeError(
                        "服务器尚未确认签到成功"
                    )

                logger.info(
                    "签到成功，服务器验证通过"
                )

                print_sign_data(verify_data)

                # 发送签到成功通知
                if args.json:
                    emit_result(verify_data, "signed")

                safe_notify(True, verify_data)

                return 0

            finally:
                context.close()

    except Exception as exc:
        if args.json:
            emit_error(exc)

        logger.error(
            "签到失败：%s - %s",
            type(exc).__name__,
            str(exc),
        )

        logger.error(
            "请检查登录状态、网络连接及签到页面"
        )

        # 发送签到失败通知
        if not args.check_only:
            safe_notify(False, exc)

        # 返回失败状态，触发 Windows 自动重试
        return 1

    finally:
        logger.info("本次任务结束")
        logger.info("=" * 45)


if __name__ == "__main__":
    sys.exit(main())
