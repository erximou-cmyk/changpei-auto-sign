from PySide6.QtCore import QThread, Signal


class TaskWorker(QThread):
    """Run a task-manager operation away from the GUI thread."""

    succeeded = Signal(object)
    failed = Signal(str)

    def __init__(self, operation, *args, parent=None, **kwargs):
        super().__init__(parent)
        self.operation = operation
        self.args = args
        self.kwargs = kwargs

    def run(self):
        try:
            result = self.operation(*self.args, **self.kwargs)
        except Exception as exc:
            self.failed.emit(str(exc))
        else:
            self.succeeded.emit(result)
