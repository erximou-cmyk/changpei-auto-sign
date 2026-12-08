
from pathlib import Path
from playwright.sync_api import sync_playwright
from session_lock import session_lock

BASE_DIR = Path(__file__).resolve().parent
PROFILE_DIR = BASE_DIR / "browser_profile"

URL = "https://www.gongzicp.com/user/sign"


def main():
    PROFILE_DIR.mkdir(parents=True, exist_ok=True)

    with session_lock(), sync_playwright() as p:
        context = p.chromium.launch_persistent_context(
    	user_data_dir=str(PROFILE_DIR),
    	channel="msedge",
    	headless=False,
    	viewport={"width": 1280, "height": 900},
    	locale="zh-CN",
    	timezone_id="Asia/Shanghai",
	)

        try:
            page = context.pages[0] if context.pages else context.new_page()

            page.goto(
                URL,
                wait_until="domcontentloaded",
                timeout=60000,
            )

            print("=" * 50)
            print("请在弹出的浏览器中登录长佩文学")
            print("登录后进入签到页面，确认账号正确")
            print("请不要直接关闭浏览器")
            print("=" * 50)

            input("确认登录成功后，回到终端按 Enter：")

            print("正在保存浏览器会话……")

        finally:
            context.close()

        print("浏览器会话已保存")
        print(f"保存位置：{PROFILE_DIR}")


if __name__ == "__main__":
    main()
