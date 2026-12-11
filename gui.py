import sys
import json
import calendar
import os

from pathlib import Path
from datetime import datetime, timezone, timedelta

from PySide6.QtCore import Qt, QProcess, QProcessEnvironment
from PySide6.QtWidgets import (
    QApplication,
    QMainWindow,
    QWidget,
    QLabel,
    QPushButton,
    QVBoxLayout,
    QHBoxLayout,
    QGridLayout,
    QFrame,
    QPlainTextEdit,
    QMessageBox,
)


BASE_DIR = Path(__file__).resolve().parent
BEIJING_TZ = timezone(timedelta(hours=8))


STYLE = """
QMainWindow, QWidget#central {
    background-color: #FAF7FC;
}

QWidget {
    font-family: "Microsoft YaHei UI";
    font-size: 13px;
    color: #665674;
}

QLabel#title {
    font-size: 25px;
    font-weight: bold;
    color: #9171B8;
}

QLabel#subtitle {
    color: #AA96BB;
    font-size: 12px;
}

QLabel#status {
    font-size: 23px;
    font-weight: bold;
    color: #8964B0;
}

QFrame#hero {
    background-color: #EFE3F8;
    border-radius: 18px;
}

QFrame#statCard {
    background-color: #FFFCFF;
    border-radius: 12px;
}

QLabel#statNumber {
    font-size: 30px;
    font-weight: bold;
    color: #A18CD1;
}

QLabel#sectionTitle {
    font-size: 17px;
    font-weight: bold;
    color: #9270B8;
}

QPushButton {
    background-color: #EDE2F5;
    color: #8967AD;
    border: none;
    border-radius: 10px;
    padding: 12px;
    font-weight: bold;
}

QPushButton:hover {
    background-color: #E2D2F0;
}

QPushButton#primary {
    background-color: #A18CD1;
    color: white;
}

QPushButton#primary:hover {
    background-color: #9076C4;
}

QPushButton:disabled {
    background-color: #E8E4EC;
    color: #B5ADBE;
}

QPlainTextEdit {
    background-color: #F4EEF8;
    border: 1px solid #E9DFF1;
    border-radius: 10px;
    padding: 8px;
    font-size: 11px;
    color: #826C98;
}
"""


class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle(
            "Changpei Auto Sign - v1.2.0-dev"
        )
        self.resize(620, 850)
        self.setMinimumSize(500, 740)

        self.process = None
        self.output_buffer = b""
        self.result = None
        self.current_action = None

        self.stat_labels = {}
        self.action_buttons = []

        self.build_ui()
        self.refresh_status()

    def build_ui(self):
        central = QWidget()
        central.setObjectName("central")
        self.setCentralWidget(central)

        layout = QVBoxLayout(central)
        layout.setContentsMargins(24, 20, 24, 20)
        layout.setSpacing(14)

        title = QLabel("长佩文学自动签到 ♡")
        title.setObjectName("title")
        layout.addWidget(title)

        subtitle = QLabel(
            "妈妈再也不会担心我的补签卡不够用啦~"
        )
        subtitle.setObjectName("subtitle")
        layout.addWidget(subtitle)

        hero = QFrame()
        hero.setObjectName("hero")

        hero_layout = QVBoxLayout(hero)
        hero_layout.setContentsMargins(18, 18, 18, 18)

        self.status_label = QLabel("正在查询签到状态")
        self.status_label.setObjectName("status")
        hero_layout.addWidget(self.status_label)

        stats_layout = QHBoxLayout()

        for key, name in [
            ("continuous", "连续签到"),
            ("total", "累计签到"),
            ("this_month", "本月签到"),
        ]:
            card = QFrame()
            card.setObjectName("statCard")

            card_layout = QVBoxLayout(card)

            number = QLabel("--")
            number.setObjectName("statNumber")
            number.setAlignment(Qt.AlignmentFlag.AlignCenter)

            caption = QLabel(name + " / 天")
            caption.setAlignment(Qt.AlignmentFlag.AlignCenter)

            card_layout.addWidget(number)
            card_layout.addWidget(caption)

            self.stat_labels[key] = number
            stats_layout.addWidget(card)

        hero_layout.addLayout(stats_layout)
        layout.addWidget(hero)

        self.month_label = QLabel()
        self.month_label.setObjectName("sectionTitle")
        layout.addWidget(self.month_label)

        self.calendar_grid = QGridLayout()
        self.calendar_grid.setSpacing(5)

        layout.addLayout(self.calendar_grid)

        now = datetime.now(BEIJING_TZ)
        self.render_calendar(now.year, now.month, [])

        buttons = QHBoxLayout()

        for name, callback in [
            ("立即签到", self.sign_now),
            ("刷新状态", self.refresh_status),
            ("重新登录", self.login),
        ]:
            button = QPushButton(name)

            if name == "立即签到":
                button.setObjectName("primary")

            button.clicked.connect(callback)
            self.action_buttons.append(button)
            buttons.addWidget(button)

        layout.addLayout(buttons)

        log_title = QLabel("运行日志")
        log_title.setObjectName("sectionTitle")
        layout.addWidget(log_title)

        self.log_box = QPlainTextEdit()
        self.log_box.setReadOnly(True)
        self.log_box.setMaximumBlockCount(500)
        self.log_box.setMinimumHeight(110)
        layout.addWidget(self.log_box, 1)

        footer = QLabel(
            "愿我们喜欢的故事永远有下一章 ♡"
        )
        footer.setObjectName("subtitle")
        footer.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(footer)

    def render_calendar(self, year, month, signed_days):
        while self.calendar_grid.count():
            item = self.calendar_grid.takeAt(0)
            widget = item.widget()

            if widget:
                widget.deleteLater()

        self.month_label.setText(
            f"{year} 年 {month} 月 · 签到日历"
        )

        for col, weekday in enumerate(
            ["一", "二", "三", "四", "五", "六", "日"]
        ):
            label = QLabel(weekday)
            label.setAlignment(Qt.AlignmentFlag.AlignCenter)
            self.calendar_grid.addWidget(label, 0, col)

        weeks = calendar.monthcalendar(year, month)
        signed_days = set(signed_days)

        now = datetime.now(BEIJING_TZ)

        for row, week in enumerate(weeks, start=1):
            for col, day in enumerate(week):

                if day == 0:
                    continue

                is_signed = day in signed_days

                is_today = (
                    year == now.year
                    and month == now.month
                    and day == now.day
                )

                label = QLabel(
                    f"{day}\n✓" if is_signed else str(day)
                )

                label.setAlignment(
                    Qt.AlignmentFlag.AlignCenter
                )
                label.setMinimumHeight(44)

                background = (
                    "#E7D8F4" if is_signed else "#F3EEF7"
                )

                color = (
                    "#8964B0" if is_signed else "#A69BAD"
                )

                border = (
                    "2px solid #A18CD1"
                    if is_today else "none"
                )

                label.setStyleSheet(
                    f"background-color: {background};"
                    f"color: {color};"
                    f"border: {border};"
                    "border-radius: 8px;"
                    "font-weight: bold;"
                )

                self.calendar_grid.addWidget(
                    label, row, col
                )

    def append_log(self, message):
        self.log_box.appendPlainText(message)

    def set_busy(self, busy):
        for button in self.action_buttons:
            button.setEnabled(not busy)

    def refresh_status(self):
        self.run_script(
            "browser_sign.py",
            ["--headless", "--check-only", "--json"],
            "query",
        )

    def sign_now(self):
        self.run_script(
            "browser_sign.py",
            ["--headless", "--json"],
            "sign",
        )

    def login(self):
        self.run_script("login.py", [], "login")

    def run_script(self, script, args, action):
        if self.process is not None:
            return

        self.current_action = action
        self.output_buffer = b""
        self.result = None

        self.set_busy(True)

        messages = {
            "query": "正在查询签到状态……",
            "sign": "正在执行签到……",
            "login": "请在浏览器中完成登录……",
        }

        self.status_label.setText(messages[action])
        self.append_log(messages[action])

        process = QProcess(self)
        self.process = process

        command = {"query": "--check", "sign": "--sign", "login": "--login"}[action]
        if getattr(sys, "frozen", False):
            worker = Path(sys.executable).with_name("ChangpeiWorker.exe")
            # Debug executable is itself console-capable.
            if Path(sys.executable).stem == "ChangpeiDebug":
                worker = Path(sys.executable)
            process.setProgram(str(worker))
            process.setArguments([command])
            process.setWorkingDirectory(str(worker.parent))
        else:
            executable = Path(sys.executable)
            if executable.name.lower() == "pythonw.exe":
                executable = executable.with_name("python.exe")
            process.setProgram(str(executable))
            process.setArguments(["-u", str(BASE_DIR / "launcher.py"), command])
            process.setWorkingDirectory(str(BASE_DIR))

        environment = (
            QProcessEnvironment.systemEnvironment()
        )

        environment.insert("PYTHONIOENCODING", "utf-8")
        environment.insert("PYTHONUTF8", "1")

        process.setProcessEnvironment(environment)

        process.setProcessChannelMode(
            QProcess.ProcessChannelMode.MergedChannels
        )

        process.readyReadStandardOutput.connect(
            self.read_output
        )

        process.finished.connect(self.process_finished)
        process.errorOccurred.connect(self.process_error)

        process.start()

    def login_prompt(self):
        result = QMessageBox.question(
            self,
            "登录长佩文学",
            "请在打开的 Edge 浏览器中完成登录。\n\n"
            "确认已经进入签到页面后，点击“是”。\n"
            "如果暂时不想登录，请点击“否”。",
            QMessageBox.StandardButton.Yes
            | QMessageBox.StandardButton.No,
        )

        if self.process is None:
            return

        if result == QMessageBox.StandardButton.Yes:
            self.process.write(b"\n")
        else:
            self.process.write(b"\n")
            self.append_log("登录操作已取消，请重新刷新确认。")

    def read_output(self):
        if self.process is None:
            return

        self.output_buffer += bytes(
            self.process.readAllStandardOutput()
        )

        while b"\n" in self.output_buffer:
            line, self.output_buffer = (
                self.output_buffer.split(b"\n", 1)
            )

            self.handle_line(
                line.decode("utf-8", errors="replace").strip()
            )

    def handle_line(self, line):
        if line.startswith("SIGN_RESULT:"):
            try:
                self.result = json.loads(
                    line.removeprefix("SIGN_RESULT:")
                )
            except json.JSONDecodeError:
                self.append_log("签到数据解析失败。")

        elif line:
            self.append_log(line)

    def update_dashboard(self, data):
        for key, label in self.stat_labels.items():
            label.setText(str(data.get(key, "--")))

        if data.get("signed_today"):
            self.status_label.setText("今日已签到 ♡")
        else:
            self.status_label.setText("今日尚未签到")

        self.render_calendar(
            data["year"],
            data["month"],
            data["signed_days"],
        )

    def process_finished(self, exit_code, exit_status):
        if self.process is None:
            return

        self.read_output()

        if self.output_buffer:
            self.handle_line(
                self.output_buffer.decode(
                    "utf-8", errors="replace"
                ).strip()
            )

        action = self.current_action
        process = self.process

        self.process = None
        process.deleteLater()
        self.set_busy(False)

        if action == "login":
            if exit_code == 0:
                self.refresh_status()
            else:
                self.status_label.setText("登录操作失败")
            return

        if (
            exit_code == 0
            and self.result
            and self.result.get("success")
        ):
            self.update_dashboard(self.result)

        else:
            self.status_label.setText("获取签到状态失败")

            for label in self.stat_labels.values():
                label.setText("--")

            now = datetime.now(BEIJING_TZ)
            self.render_calendar(now.year, now.month, [])

            if self.result:
                self.append_log(
                    self.result.get("message", "未知错误")
                )

    def process_error(self, error):
        self.append_log(f"进程异常：{error}")

        if error == QProcess.ProcessError.FailedToStart:
            if self.process:
                self.process.deleteLater()
                self.process = None

            self.status_label.setText("程序启动失败")
            self.set_busy(False)

    def closeEvent(self, event):
        if self.process is not None:
            QMessageBox.information(
                self,
                "请稍等",
                "当前正在执行签到或登录任务，"
                "请等待任务结束后再关闭窗口。",
            )
            event.ignore()
        else:
            event.accept()


def main():
    app = QApplication(sys.argv)
    app.setStyleSheet(STYLE)

    window = MainWindow()
    window.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()