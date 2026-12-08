from PySide6.QtCore import Qt, QTime
from PySide6.QtWidgets import (
    QDialog, QLabel, QPushButton, QCheckBox, QTimeEdit, QSpinBox,
    QVBoxLayout, QHBoxLayout, QFormLayout, QFrame, QMessageBox,
    QApplication,
)

from task_manager import get_task_status, update_task
from task_worker import TaskWorker
from themes import dialog_stylesheet


class TaskSettingsDialog(QDialog):
    def __init__(self, parent=None, theme_name="lavender"):
        super().__init__(parent)
        self.theme_name = theme_name
        self.worker = None
        self.task_data = None

        self.setWindowTitle("自动签到管理")
        self.setMinimumWidth(390)
        self.setModal(True)
        self.setStyleSheet(dialog_stylesheet(theme_name))

        self.build_ui()
        self.load_settings()

    def build_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(22, 20, 22, 18)
        layout.setSpacing(10)

        title = QLabel("自动签到管理 ♡")
        title.setObjectName("sectionTitle")
        layout.addWidget(title)

        self.status = QLabel("正在读取任务状态……")
        self.status.setObjectName("taskStatus")
        self.status.setWordWrap(True)
        layout.addWidget(self.status)

        self.enabled = QCheckBox("启用每日自动签到")
        layout.addWidget(self.enabled)

        form = QFormLayout()
        form.setHorizontalSpacing(14)
        form.setVerticalSpacing(8)

        self.time_edit = QTimeEdit()
        self.time_edit.setDisplayFormat("HH:mm")
        form.addRow("每日签到时间", self.time_edit)
        layout.addLayout(form)

        hint = QLabel(
            "签到时间使用电脑本地时间。\n"
            "关闭桌面便签后，定时任务仍可运行。"
        )
        hint.setWordWrap(True)
        hint.setObjectName("subtitle")
        layout.addWidget(hint)

        line = QFrame()
        line.setFrameShape(QFrame.Shape.HLine)
        layout.addWidget(line)

        self.next_run = QLabel("下次执行：--")
        self.last_run = QLabel("最近执行：--")
        self.last_result = QLabel("执行结果：--")
        for label in (self.next_run, self.last_run, self.last_result):
            layout.addWidget(label)

        section = QLabel("高级设置")
        section.setObjectName("sectionTitle")
        layout.addWidget(section)

        self.wake = QCheckBox("允许从睡眠状态唤醒电脑")
        self.catch_up = QCheckBox("错过时间后尽快补执行")
        self.battery = QCheckBox("使用电池时允许签到")
        self.retry = QCheckBox("签到失败后自动重试")

        for checkbox in (
            self.wake, self.catch_up, self.battery, self.retry
        ):
            layout.addWidget(checkbox)

        retry_form = QFormLayout()
        retry_form.setHorizontalSpacing(14)
        retry_form.setVerticalSpacing(7)

        self.retry_count = QSpinBox()
        self.retry_count.setRange(1, 10)
        self.retry_count.setSuffix(" 次")

        self.retry_interval = QSpinBox()
        self.retry_interval.setRange(1, 60)
        self.retry_interval.setSuffix(" 分钟")

        retry_form.addRow("重试次数", self.retry_count)
        retry_form.addRow("重试间隔", self.retry_interval)
        layout.addLayout(retry_form)

        self.retry.toggled.connect(self.retry_count.setEnabled)
        self.retry.toggled.connect(self.retry_interval.setEnabled)

        buttons = QHBoxLayout()
        self.save_button = QPushButton("保存设置")
        self.save_button.setObjectName("primary")
        self.save_button.clicked.connect(self.save_settings)

        cancel = QPushButton("关闭")
        cancel.clicked.connect(self.reject)

        buttons.addWidget(cancel)
        buttons.addWidget(self.save_button)
        layout.addLayout(buttons)

    def _start_worker(self, operation, success_callback):
        if self.worker is not None and self.worker.isRunning():
            return

        self.save_button.setEnabled(False)
        self.status.setText("正在与 Windows 任务计划程序通信……")

        worker = TaskWorker(operation, parent=self)
        self.worker = worker
        worker.succeeded.connect(success_callback)
        worker.failed.connect(self._worker_failed)
        worker.finished.connect(self._worker_finished)
        worker.start()

    def _worker_finished(self):
        worker = self.worker
        self.worker = None
        if worker is not None:
            worker.deleteLater()

    def _worker_failed(self, message):
        self.status.setText("操作失败：" + message)
        self.save_button.setEnabled(True)
        QMessageBox.warning(self, "任务管理失败", message)

    def load_settings(self):
        self._start_worker(get_task_status, self._populate_settings)

    def _populate_settings(self, data):
        self.task_data = data

        if not data.get("exists"):
            self.status.setText("未找到自动签到任务，请先运行 setup.bat。")
            self.save_button.setEnabled(False)
            return

        if not data.get("supported_trigger"):
            self.status.setText("当前任务使用特殊触发器，暂不支持修改。")
            self.save_button.setEnabled(False)
            return

        self.enabled.setChecked(data["enabled"])
        self.status.setText(
            "自动签到已启用" if data["enabled"] else "自动签到已暂停"
        )

        parsed_time = QTime.fromString(data["time"], "HH:mm")
        if parsed_time.isValid():
            self.time_edit.setTime(parsed_time)

        self.next_run.setText(
            "下次执行：" + (
                data["next_run"] if data["enabled"] else "已暂停"
            )
        )
        self.last_run.setText("最近执行：" + data["last_run"])

        result = data["last_result"]
        self.last_result.setText(
            "执行结果：" + ("成功" if result == 0 else f"状态码 {result}")
        )

        self.wake.setChecked(data["wake"])
        self.catch_up.setChecked(data["catch_up"])
        self.battery.setChecked(data["battery"])

        retry_enabled = data["retry_count"] > 0
        self.retry.setChecked(retry_enabled)
        self.retry_count.setValue(max(1, data["retry_count"]))
        self.retry_interval.setValue(max(1, data["retry_interval"]))
        self.retry_count.setEnabled(retry_enabled)
        self.retry_interval.setEnabled(retry_enabled)

        self.save_button.setEnabled(data["state"] != "Running")

    def save_settings(self):
        if self.worker is not None and self.worker.isRunning():
            return

        config = {
            "enabled": self.enabled.isChecked(),
            "time": self.time_edit.time().toString("HH:mm"),
            "wake": self.wake.isChecked(),
            "catch_up": self.catch_up.isChecked(),
            "battery": self.battery.isChecked(),
            "retry_count": self.retry_count.value() if self.retry.isChecked() else 0,
            "retry_interval": self.retry_interval.value(),
        }

        self._start_worker(
            lambda: update_task(config),
            self._save_succeeded,
        )

    def _save_succeeded(self, data):
        self.task_data = data
        self.status.setText(
            "自动签到已启用" if data["enabled"] else "自动签到已暂停"
        )
        self.next_run.setText(
            "下次执行：" + (
                data["next_run"] if data["enabled"] else "已暂停"
            )
        )
        self.last_run.setText("最近执行：" + data["last_run"])
        result = data["last_result"]
        self.last_result.setText(
            "执行结果：" + ("成功" if result == 0 else f"状态码 {result}")
        )
        QMessageBox.information(
            self, "保存成功", "自动签到设置已更新。"
        )
        self.save_button.setEnabled(data["state"] != "Running")

    def closeEvent(self, event):
        if self.worker is not None and self.worker.isRunning():
            QMessageBox.information(
                self, "请稍等", "正在与 Windows 任务计划程序通信，请稍后关闭。"
            )
            event.ignore()
            return
        event.accept()
