import sys

from PySide6.QtCore import Qt, QSettings, QTimer, QLockFile
from PySide6.QtWidgets import (
    QApplication,
    QLabel,
    QPushButton,
    QHBoxLayout,
    QMenu,
    QSystemTrayIcon,
    QStyle,
    QWidget,
    QFrame,
    QMessageBox,
)

from gui import MainWindow, STYLE
from themes import THEMES, recolor
from app_icon import create_icon
from task_settings import TaskSettingsDialog
from task_manager import get_task_status
from task_worker import TaskWorker
from startup_manager import is_startup_enabled, set_startup_enabled


class DesktopWidget(MainWindow):

    def __init__(self):
        self.settings = QSettings(
            "ChangpeiAutoSign", "DesktopWidget"
        )

        super().__init__()

        self.mode = self.settings.value(
            "mode", "compact"
        )

        self.pinned = self.settings.value(
            "pinned", False, type=bool
        )

        self.opacity = self.settings.value(
            "opacity", 100, type=int
        )

        self.theme_name = self.settings.value(
            "theme", "lavender"
        )
        if self.theme_name not in THEMES:
            self.theme_name = "lavender"

        self.drag_position = None
        self.quitting = False

        self.prepare_widget()
        self.create_tray()
        self.apply_mode(self.mode)

        position = self.settings.value("position")

        if position is not None:
            self.move(position)

        self.refresh_timer = QTimer(self)
        self.refresh_timer.timeout.connect(
            self.refresh_status
        )
        self.refresh_timer.start(30 * 60 * 1000)

        self.task_status_worker = None
        self.task_status_timer = QTimer(self)
        self.task_status_timer.timeout.connect(self.refresh_task_status)
        self.task_status_timer.start(60 * 1000)
        QTimer.singleShot(500, self.refresh_task_status)

    def prepare_widget(self):
        layout = self.centralWidget().layout()

        # 保存原窗口各区域
        self.title_widget = layout.itemAt(0).widget()
        self.subtitle_widget = layout.itemAt(1).widget()
        self.hero_widget = layout.itemAt(2).widget()
        self.log_title = layout.itemAt(6).widget()
        self.footer_widget = layout.itemAt(8).widget()

        self.stat_cards = [
            label.parentWidget()
            for label in self.stat_labels.values()
        ]

        self.title_widget.hide()

        header = QHBoxLayout()

        self.header_label = QLabel("长佩签到 ♡")
        self.header_label.setStyleSheet(
            "font-size: 15px;"
            "font-weight: bold;"
            "color: #9171B8;"
        )

        self.header_label.mousePressEvent = (
            self.drag_start
        )
        self.header_label.mouseMoveEvent = (
            self.drag_move
        )
        self.header_label.mouseReleaseEvent = (
            self.drag_end
        )

        header.addWidget(self.header_label, 1)

        self.pin_button = QPushButton("置顶")
        self.pin_button.clicked.connect(
            self.toggle_pin
        )
        header.addWidget(self.pin_button)

        settings_button = QPushButton("⚙")
        settings_button.clicked.connect(
            self.show_settings
        )
        header.addWidget(settings_button)

        hide_button = QPushButton("−")
        hide_button.clicked.connect(self.hide_widget)
        header.addWidget(hide_button)

        for button in [
            self.pin_button,
            settings_button,
            hide_button,
        ]:
            button.setFixedHeight(28)
            button.setStyleSheet(
                "padding: 3px 8px;"
                "border-radius: 6px;"
            )

        layout.insertLayout(0, header)

        self.task_status_label = QLabel("自动签到状态：正在读取……")
        self.task_status_label.setObjectName("taskStatus")
        self.task_status_label.setStyleSheet(
            "font-size: 10px; padding: 4px 7px; border-radius: 7px;"
        )
        layout.insertWidget(1, self.task_status_label)

    def drag_start(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            self.drag_position = (
                event.globalPosition().toPoint()
                - self.frameGeometry().topLeft()
            )

    def drag_move(self, event):
        if self.drag_position is not None:
            self.move(
                event.globalPosition().toPoint()
                - self.drag_position
            )

    def drag_end(self, event):
        self.drag_position = None
        self.save_settings()

    def apply_mode(self, mode):
        if mode not in ("mini", "compact", "full"):
            mode = "compact"

        self.mode = mode
        full = mode == "full"
        mini = mode == "mini"

        self.setMinimumSize(0, 0)
        self.setMaximumSize(16777215, 16777215)

        self.subtitle_widget.setVisible(full)
        self.log_title.setVisible(full)
        self.log_box.setVisible(full)
        self.month_label.setVisible(not mini)

        for i in range(self.calendar_grid.count()):
            widget = self.calendar_grid.itemAt(i).widget()

            if widget:
                widget.setVisible(not mini)
                widget.setMinimumHeight(
                    44 if full else 24
                )

        for i, card in enumerate(self.stat_cards):
            card.setVisible(not mini or i == 0)

        for label in self.stat_labels.values():
            label.setStyleSheet(
                f"font-size: {30 if full else 23}px;"
                "font-weight: bold;"
                "color: #A18CD1;"
            )

        self.status_label.setStyleSheet(
            f"font-size: {23 if full else 17}px;"
            "font-weight: bold;"
            "color: #8964B0;"
        )

        if mini:
    	    self.status_label.setFixedHeight(20)
    	    self.status_label.setContentsMargins(0, 0, 0, 0)
        else:
    	    self.status_label.setMinimumHeight(0)
    	    self.status_label.setMaximumHeight(16777215)

        for i, button in enumerate(self.action_buttons):
            button.setVisible(full or i == 0)

            button.setStyleSheet(
                "padding: 8px;"
                "border-radius: 8px;"
            )

        layout = self.centralWidget().layout()

        if full:
            layout.setContentsMargins(24, 20, 24, 20)
            layout.setSpacing(14)
            self.resize(620, 870)

        elif mini:
            layout.setContentsMargins(10, 10, 10, 10)
            layout.setSpacing(6)
            self.resize(260, 210)

        else:
            layout.setContentsMargins(12, 12, 12, 12)
            layout.setSpacing(6)
            self.resize(300, 430)

        if hasattr(self, 'calendar_data'):
            self.render_calendar(*self.calendar_data)
        self.adapt_layout()
        self.apply_window_flags()
        self.save_settings()


    
    def adapt_layout(self):
        full = self.mode == "full"
        mini = self.mode == "mini"

        base_size = 13 if full else (10 if mini else 11)

        self.centralWidget().setStyleSheet(
            f"QWidget {{ font-size: {base_size}px; }}"
        )

        # ==================== 顶部标题 ====================

        self.header_label.setStyleSheet(
            f"font-size: {20 if full else (13 if mini else 14)}px;"
            "font-weight: bold;"
            "color: #9171B8;"
        )

        self.status_label.setStyleSheet(
            f"font-size: {23 if full else (15 if mini else 17)}px;"
            "font-weight: bold;"
            "color: #8964B0;"
        )

        self.month_label.setStyleSheet(
            f"font-size: {17 if full else 13}px;"
            "font-weight: bold;"
            "color: #9270B8;"
        )

        self.footer_widget.setStyleSheet(
            f"font-size: {12 if full else 9}px;"
            "color: #AA96BB;"
        )

        # ==================== 外层签到卡片 ====================

        hero_layout = self.hero_widget.layout()

        if mini:
            hero_layout.setContentsMargins(10, 5, 10, 6)
            hero_layout.setSpacing(0)
        elif full:
            hero_layout.setContentsMargins(18, 18, 18, 18)
            hero_layout.setSpacing(8)
        else:
            hero_layout.setContentsMargins(10, 10, 10, 10)
            hero_layout.setSpacing(5)

        self.hero_widget.setMinimumHeight(0)
        self.hero_widget.setMaximumHeight(16777215)

        # ==================== 内层统计卡片 ====================

        for card in self.stat_cards:

            card_layout = card.layout()

            # 先解除之前可能存在的固定高度限制
            card.setMinimumHeight(0)
            card.setMaximumHeight(16777215)

            for label in card.findChildren(QLabel):
                label.setMinimumHeight(0)
                label.setMaximumHeight(16777215)

            if mini:
                # 极简模式：统一控制白色卡片高度
                card_layout.setContentsMargins(2, 2, 2, 2)
                card_layout.setSpacing(0)

                card.setFixedHeight(44)

            elif full:
                card_layout.setContentsMargins(9, 9, 9, 9)
                card_layout.setSpacing(5)

            else:
                card_layout.setContentsMargins(3, 3, 3, 3)
                card_layout.setSpacing(2)

            for label in card.findChildren(QLabel):

                if label.objectName() == "statNumber":

                    number_size = (
                        30 if full else (18 if mini else 24)
                    )

                    label.setStyleSheet(
                        f"font-size: {number_size}px;"
                        "font-weight: bold;"
                        "color: #A18CD1;"
                    )

                    if mini:
                        label.setFixedHeight(21)

                else:

                    caption_size = (
                        13 if full else (9 if mini else 10)
                    )

                    label.setStyleSheet(
                        f"font-size: {caption_size}px;"
                        "color: #9270B8;"
                    )

                    if not full:
                        label.setText(
                            label.text().split(" / ")[0]
                        )

                    if mini:
                        label.setFixedHeight(13)

        # ==================== 日历布局 ====================

        self.calendar_grid.setSpacing(
            5 if full else 3
        )

        for col in range(7):
            self.calendar_grid.setColumnStretch(col, 1)

        for i in range(self.calendar_grid.count()):

            item = self.calendar_grid.itemAt(i)
            widget = item.widget()

            if widget is None:
                continue

            row, col, _, _ = (
                self.calendar_grid.getItemPosition(i)
            )

            widget.setVisible(not mini)
            widget.setMinimumWidth(0)

            if row == 0:
                widget.setFixedHeight(
                    22 if full else 16
                )

                widget.setStyleSheet(
                    f"font-size: {13 if full else 10}px;"
                    "color: #A18CD1;"
                )
                continue

            content = widget.text()
            day = content.splitlines()[0]

            if not full:
                widget.setText(day)

            widget.setFixedHeight(
                44 if full else 25
            )

            widget.setStyleSheet(
                widget.styleSheet()
                + f"font-size: {13 if full else 11}px;"
                + "padding: 0px;"
            )

        # ==================== 操作按钮 ====================

        for button in self.action_buttons:
            button.setMinimumHeight(
                38 if full else 28
            )

        # ==================== 刷新布局 ====================

        self.hero_widget.layout().activate()

        self.centralWidget().layout().activate()

        self.centralWidget().adjustSize()


    def render_calendar(self, year, month, signed_days):
        super().render_calendar(year, month, signed_days)

        self.calendar_data = (
            year, month, list(signed_days)
        )

        if hasattr(self, "mode"):
            self.adapt_layout()

    def apply_window_flags(self):
        position = self.pos()

        if self.mode == "full":
            flags = Qt.WindowType.Window
        else:
            flags = (
                Qt.WindowType.Tool
                | Qt.WindowType.FramelessWindowHint
            )

        if self.pinned:
            flags |= Qt.WindowType.WindowStaysOnTopHint

        self.hide()

        self.setMinimumSize(0, 0)
        self.setMaximumSize(16777215, 16777215)

        self.setWindowFlags(flags)
        self.apply_rounded_background()

        if self.mode == "mini":
            self.setFixedSize(260, 210)
        elif self.mode == "compact":
            self.setFixedSize(300, 430)
        else:
            self.resize(620, 870)

        self.setWindowOpacity(self.opacity / 100)

        self.pin_button.setText(
            "已置顶" if self.pinned else "置顶"
        )

        self.apply_theme()
        self.move(position)
        self.show()


    def apply_theme(self):
        theme = THEMES[self.theme_name]

        QApplication.instance().setStyleSheet(
            recolor(STYLE, self.theme_name)
        )

        for widget in self.findChildren(QWidget):
            style = widget.styleSheet()

            if not style:
                continue

            previous = widget.property("themed_style")
            original = widget.property("original_style")

            if original is None or style != previous:
                original = style

            updated = recolor(original, self.theme_name)

            widget.setProperty("original_style", original)
            widget.setProperty("themed_style", updated)
            widget.setStyleSheet(updated)

        icon = create_icon(theme["primary"])
        self.setWindowIcon(icon)
        self.tray.setIcon(icon)

        self.apply_rounded_background()
        if hasattr(self, "task_status_label"):
            self.task_status_label.setStyleSheet(
                "font-size: 10px; padding: 5px 8px; border-radius: 7px;"
                f"background-color: {theme['hero']}; color: {theme['text']};"
            )

    def change_theme(self, name):
        if name not in THEMES:
            return

        self.theme_name = name
        self.apply_theme()
        self.save_settings()

    def apply_rounded_background(self):
        theme = THEMES[self.theme_name]
        compact = self.mode != "full"

        self.setAttribute(
            Qt.WidgetAttribute.WA_TranslucentBackground,
            compact
        )

        if compact:
            self.setStyleSheet(
                "QMainWindow { background: transparent; }"
            )

            self.centralWidget().setStyleSheet(
                "QWidget#central {"
                f"background-color: {theme['background']};"
                "border-radius: 16px;"
                "}"
                f"QWidget {{ font-size: {10 if self.mode == 'mini' else 11}px; }}"
            )
        else:
            self.setStyleSheet("")
            self.centralWidget().setStyleSheet(
                "QWidget#central {"
                f"background-color: {theme['background']};"
                "border-radius: 0px;"
                "}"
                "QWidget { font-size: 13px; }"
            )

    def toggle_pin(self):
        self.pinned = not self.pinned
        self.apply_window_flags()
        self.save_settings()

    def show_task_settings(self):
        dialog = TaskSettingsDialog(self, theme_name=self.theme_name)
        dialog.exec()
        self.refresh_task_status()

    def refresh_task_status(self):
        if self.task_status_worker is not None and self.task_status_worker.isRunning():
            return

        worker = TaskWorker(get_task_status, parent=self)
        self.task_status_worker = worker
        worker.succeeded.connect(self._task_status_loaded)
        worker.failed.connect(self._task_status_failed)
        worker.finished.connect(self._task_status_worker_finished)
        worker.start()

    def _task_status_loaded(self, data):
        if not hasattr(self, "task_status_label"):
            return

        if not data.get("exists"):
            message = "自动签到任务未安装"
        elif not data.get("enabled"):
            message = "自动签到已暂停"
        elif not data.get("supported_trigger"):
            message = "自动签到已启用 · 触发器需检查"
        else:
            next_run = data.get("next_run", "")
            try:
                next_time = next_run.split(" ")[1][:5]
            except (IndexError, AttributeError):
                next_time = "--:--"
            message = f"自动签到已启用 · 下次 {next_time}"

        self.task_status_label.setText(message)
        theme = THEMES[self.theme_name]
        self.task_status_label.setStyleSheet(
            "font-size: 10px; padding: 5px 8px; border-radius: 7px;"
            f"background-color: {theme['hero']}; color: {theme['text']};"
        )

    def _task_status_failed(self, message):
        if hasattr(self, "task_status_label"):
            self.task_status_label.setText("自动签到状态暂不可用")
        self.append_log("读取 Windows 自动签到任务失败：" + message)

    def _task_status_worker_finished(self):
        worker = self.task_status_worker
        self.task_status_worker = None
        if worker is not None:
            worker.deleteLater()

    def toggle_startup(self, enabled):
        try:
            actual = set_startup_enabled(enabled)
        except Exception as exc:
            QMessageBox.warning(self, "开机自启动设置失败", str(exc))
            return

        if actual != enabled:
            QMessageBox.warning(
                self, "设置未生效",
                "Windows 未能确认开机自启动设置，请检查权限或注册表状态。"
            )
        else:
            self.append_log(
                "已开启开机自启动。" if enabled else "已关闭开机自启动。"
            )

    def show_settings(self):
        menu = QMenu(self)

        menu.addAction(
            "\u81ea\u52a8\u7b7e\u5230\u7ba1\u7406",
            self.show_task_settings
        )

        menu.addSeparator()

        startup_action = menu.addAction("开机时启动桌面便签")
        startup_action.setCheckable(True)
        startup_action.setChecked(is_startup_enabled())
        startup_action.toggled.connect(self.toggle_startup)

        menu.addSeparator()

        modes = menu.addMenu("桌面显示模式")

        for name, mode in [
            ("极简便签", "mini"),
            ("日历便签", "compact"),
            ("完整管理窗口", "full"),
        ]:
            action = modes.addAction(name)
            action.setCheckable(True)
            action.setChecked(self.mode == mode)

            action.triggered.connect(
                lambda checked=False, m=mode:
                self.apply_mode(m)
            )

        theme_menu = menu.addMenu(
            "\u989c\u8272\u4e3b\u9898"
        )

        for key, theme in THEMES.items():
            action = theme_menu.addAction(theme["name"])
            action.setCheckable(True)
            action.setChecked(self.theme_name == key)
            action.triggered.connect(
                lambda checked=False, k=key:
                self.change_theme(k)
            )

        opacity_menu = menu.addMenu(
            "\u7a97\u53e3\u900f\u660e\u5ea6"
        )

        for value in [100, 90, 80, 70, 60, 50]:
            action = opacity_menu.addAction(
                f"{value}%"
            )

            action.setCheckable(True)
            action.setChecked(self.opacity == value)

            action.triggered.connect(
                lambda checked=False, v=value:
                self.change_opacity(v)
            )

        menu.addSeparator()
        menu.addAction("刷新签到状态", self.refresh_status)
        menu.addAction("重新登录", self.login)
        menu.addAction("隐藏便签", self.hide_widget)
        menu.addAction("退出程序", self.quit_app)

        menu.exec(self.cursor().pos())

    def change_opacity(self, value):
        self.opacity = value
        self.setWindowOpacity(value / 100)
        self.save_settings()

    def create_tray(self):
        self.tray = QSystemTrayIcon(self)

        self.tray.setIcon(
            self.style().standardIcon(
                QStyle.StandardPixmap.SP_ComputerIcon
            )
        )

        self.tray.setToolTip("长佩文学自动签到")

        menu = QMenu(self)

        menu.addAction("显示便签", self.show)
        menu.addAction(
            "极简便签",
            lambda: self.apply_mode("mini")
        )
        menu.addAction(
            "日历便签",
            lambda: self.apply_mode("compact")
        )
        menu.addAction(
            "完整管理窗口",
            lambda: self.apply_mode("full")
        )

        menu.addSeparator()
        menu.addAction("刷新状态", self.refresh_status)
        menu.addAction("立即签到", self.sign_now)
        menu.addAction("退出", self.quit_app)

        self.tray.setContextMenu(menu)
        self.tray.activated.connect(
            self.tray_activated
        )
        self.tray.show()

    def tray_activated(self, reason):
        if reason in (
            QSystemTrayIcon.ActivationReason.Trigger,
            QSystemTrayIcon.ActivationReason.DoubleClick,
        ):
            self.show()
            self.raise_()
            self.activateWindow()

    def hide_widget(self):
        self.save_settings()

        if QSystemTrayIcon.isSystemTrayAvailable():
            self.hide()
        else:
            self.showMinimized()

    def save_settings(self):
        self.settings.setValue("theme", self.theme_name)
        self.settings.setValue("mode", self.mode)
        self.settings.setValue("pinned", self.pinned)
        self.settings.setValue("opacity", self.opacity)
        self.settings.setValue("position", self.pos())
        self.settings.sync()

    def update_dashboard(self, data):
        super().update_dashboard(data)

        if not hasattr(self, "mode"):
            return

        mini = self.mode == "mini"
        full = self.mode == "full"

        for i in range(self.calendar_grid.count()):
            widget = self.calendar_grid.itemAt(i).widget()

            if widget:
                widget.setVisible(not mini)
                widget.setMinimumHeight(
                    44 if full else 24
                )

        self.adapt_layout()
        self.apply_theme()

        self.action_buttons[0].setText(
            "今日已签到 ♡"
            if data.get("signed_today")
            else "立即签到"
        )

        self.action_buttons[0].setEnabled(
            not data.get("signed_today")
        )

    def quit_app(self):
        if self.process is not None:
            self.show()
            self.append_log(
                "请等待当前任务结束后再退出。"
            )
            return

        self.quitting = True
        self.save_settings()
        self.tray.hide()
        QApplication.instance().quit()

    def closeEvent(self, event):
        self.save_settings()

        if self.quitting:
            event.accept()
        else:
            event.ignore()
            self.hide_widget()


def main():
    app = QApplication(sys.argv)
    app.setOrganizationName("ChangpeiAutoSign")
    app.setApplicationName("DesktopWidget")
    app.setQuitOnLastWindowClosed(False)
    app.setStyleSheet(STYLE)

    lock_dir = (
        __import__("pathlib").Path.home()
        / "AppData" / "Local" / "ChangpeiAutoSign"
    )
    lock_dir.mkdir(parents=True, exist_ok=True)
    lock = QLockFile(str(lock_dir / "desktop.lock"))
    if not lock.tryLock(100):
        QMessageBox.information(
            None,
            "长佩签到",
            "桌面便签已经在运行中，可以从系统托盘打开。"
        )
        return

    window = DesktopWidget()
    window.show()

    exit_code = app.exec()
    lock.unlock()
    sys.exit(exit_code)


if __name__ == "__main__":
    main()