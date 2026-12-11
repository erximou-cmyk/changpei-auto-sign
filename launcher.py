"""Single executable command dispatcher."""
import argparse
import sys
import os

# Set before importing any data-path consumer.
os.environ["CHANGPEI_SHARED_DATA"] = "1"

def main(argv=None):
    parser = argparse.ArgumentParser(prog="ChangpeiAutoSign")
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--sign", action="store_true", help="Run automatic sign-in")
    group.add_argument("--check", action="store_true", help="Query sign-in status")
    group.add_argument("--login", action="store_true", help="Open login browser")
    args, extra = parser.parse_known_args(argv)

    if getattr(sys, "frozen", False) and (args.sign or args.check or args.login):
        from pathlib import Path
        import subprocess
        if Path(sys.executable).stem == "ChangpeiAutoSign":
            worker = Path(sys.executable).with_name("ChangpeiWorker.exe")
            return subprocess.call([str(worker), *sys.argv[1:]], creationflags=subprocess.CREATE_NO_WINDOW)

    from app_paths import ensure_user_data
    ensure_user_data()

    if args.sign or args.check:
        import browser_sign
        forwarded = ["--headless", "--json"]
        if args.check:
            forwarded.append("--check-only")
        return browser_sign.main(forwarded)

    if args.login:
        import login
        return login.main()

    from desktop_widget import main as desktop_main
    desktop_main()
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
