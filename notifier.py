
import logging
from winotify import Notification

logger = logging.getLogger(__name__)


def send_notification(title, message):
    try:
        toast = Notification(
            app_id="长佩文学自动签到",
            title=title,
            msg=message,
            duration="short",
        )

        # 静音通知，避免凌晨打扰休息
        toast.show()

        logger.info("桌面通知已提交")

    except Exception as exc:
        logger.warning("桌面通知发送失败：%s", exc)


def notify_success(sign_data):
    message = (
        f"连续签到：{sign_data['continuous']} 天\n"
        f"累计签到：{sign_data['total']} 天\n"
        f"本月签到：{sign_data['thisMonth']} 天"
    )

    send_notification(
        "长佩文学签到成功",
        message,
    )


def notify_failure(error):
    send_notification(
        "长佩文学签到失败",
        f"错误类型：{type(error).__name__}\n"
        "计划任务将按配置尝试重试，请留意日志。",
    )


if __name__ == "__main__":
    notify_success({
        "continuous": 127,
        "total": 247,
        "thisMonth": 5,
    })
