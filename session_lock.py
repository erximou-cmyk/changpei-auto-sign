import msvcrt
import time

from pathlib import Path
from contextlib import contextmanager


BASE_DIR = Path(__file__).resolve().parent
LOCK_FILE = BASE_DIR / ".session.lock"


class SessionBusyError(RuntimeError):
    """浏览器登录会话正在被其他任务使用。"""


@contextmanager
def session_lock(timeout=30):
    with open(LOCK_FILE, "a+b") as file:
        file.seek(0, 2)

        if file.tell() == 0:
            file.write(b"\0")
            file.flush()

        deadline = time.monotonic() + timeout

        while True:
            file.seek(0)

            try:
                msvcrt.locking(
                    file.fileno(),
                    msvcrt.LK_NBLCK,
                    1,
                )
                break

            except OSError:
                if time.monotonic() >= deadline:
                    raise SessionBusyError(
                        "浏览器会话正在使用中，请稍后重试。"
                    )

                time.sleep(0.5)

        try:
            yield

        finally:
            file.seek(0)

            msvcrt.locking(
                file.fileno(),
                msvcrt.LK_UNLCK,
                1,
            )