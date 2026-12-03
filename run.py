
import os
import sys
import logging
import requests

from pathlib import Path
from datetime import datetime, timezone, timedelta
from dotenv import load_dotenv

# ==================== 基础配置 ====================

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")

BASE_URL = "https://www.gongzicp.com"
QUERY_URL = BASE_URL + "/webapi/user/getSignDate"
SIGN_URL = BASE_URL + "/webapi/user/signHandle"

BEIJING_TZ = timezone(timedelta(hours=8))

LOG_DIR = BASE_DIR / "logs"
LOG_DIR.mkdir(exist_ok=True)

today = datetime.now(BEIJING_TZ)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[
        logging.FileHandler(
            LOG_DIR / f"{today:%Y-%m-%d}.log",
            encoding="utf-8"
        ),
        logging.StreamHandler(sys.stdout)
    ]
)

logger = logging.getLogger("changpei")

# ==================== 登录凭证 ====================

authorization = os.getenv("CP_AUTHORIZATION")
token = os.getenv("CP_TOKEN")
cookie = os.getenv("CP_COOKIE")

session = requests.Session()

session.headers.update({
    "Accept": "application/json, text/plain, */*",
    "Content-Type": "application/json",
    "Authorization": authorization or "",
    "Token": token or "",
    "Cookie": cookie or "",
    "Client": "h5",
    "Origin": BASE_URL,
    "Referer": BASE_URL + "/user/sign",
    "User-Agent": "Mozilla/5.0"
})

# ==================== 查询签到状态 ====================

def get_sign_data():
    response = session.get(
        QUERY_URL,
        timeout=20,
        allow_redirects=False
    )

    if response.status_code != 200:
        raise RuntimeError(
            f"查询接口 HTTP 状态码：{response.status_code}"
        )

    result = response.json()

    if result.get("code") != 200:
        raise RuntimeError(
            f"查询失败，业务状态码：{result.get('code')}"
        )

    return result["data"]["signData"]


def print_sign_data(data):
    logger.info("连续签到：%s 天", data.get("continuous"))
    logger.info("累计签到：%s 天", data.get("total"))
    logger.info("本月签到：%s 天", data.get("thisMonth"))
    logger.info("本月签到日期：%s", data.get("list"))

# ==================== 执行签到 ====================

def sign():
    response = session.post(
        SIGN_URL,
        timeout=20,
        allow_redirects=False
    )

    if response.status_code != 200:
        raise RuntimeError(
            f"签到接口 HTTP 状态码：{response.status_code}"
        )

    result = response.json()

    if result.get("code") != 200:
        raise RuntimeError(
            f"签到失败，业务状态码：{result.get('code')}"
        )

    logger.info("签到请求成功，正在复查结果")

# ==================== 主程序 ====================

def main():
    logger.info("=" * 40)
    logger.info("长佩文学自动签到程序启动")

    if not all([authorization, token, cookie]):
        logger.error("登录凭证不完整，请检查 .env")
        return 1

    try:
        today_day = datetime.now(BEIJING_TZ).day
        data = get_sign_data()

        logger.info("签到状态查询成功")
        print_sign_data(data)

        if today_day in data["list"]:
            logger.info("今日已经签到，无需重复签到")
            return 0

        if "--check-only" in sys.argv:
            logger.info("今日尚未签到")
            logger.info("当前为只读测试模式，不执行签到")
            return 0

        logger.info("今日尚未签到，开始执行签到")
        sign()

        data = get_sign_data()

        if today_day not in data["list"]:
            raise RuntimeError("签到结果复查失败")

        logger.info("今日签到成功！")
        print_sign_data(data)
        return 0

    except Exception as e:
        logger.error("程序运行失败：%s", type(e).__name__)

        if isinstance(e, RuntimeError):
            logger.error("%s", e)

        return 1

    finally:
        logger.info("本次任务结束")
        logger.info("=" * 40)


if __name__ == "__main__":
    raise SystemExit(main())
