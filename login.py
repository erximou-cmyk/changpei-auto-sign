"""Interactive Edge login flow for source and frozen builds."""
from playwright.sync_api import sync_playwright, Error
from session_lock import session_lock
from app_paths import PROFILE_DIR, ensure_user_data

URL = "https://www.gongzicp.com/user/sign"

def main():
    ensure_user_data()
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
            page.goto(URL, wait_until="domcontentloaded", timeout=60000)
            print("请在打开的 Edge 浏览器中登录长佩。登录完成后关闭浏览器窗口即可。", flush=True)
            # Closing the Edge window ends this flow; no console input is required.
            while context.pages:
                page = context.pages[0]
                try:
                    page.wait_for_timeout(500)
                except Exception:
                    break
                if page.is_closed():
                    break
        finally:
            try:
                context.close()
            except Error:
                if context.browser and context.browser.is_connected():
                    raise
    print("浏览器会话已保存。", flush=True)
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
