from PySide6.QtCore import Qt, QRectF
from PySide6.QtGui import (
    QColor,
    QIcon,
    QPainter,
    QPainterPath,
    QPixmap,
    QPen,
)


def create_icon(color="#A18CD1"):
    pixmap = QPixmap(128, 128)
    pixmap.fill(Qt.GlobalColor.transparent)

    painter = QPainter(pixmap)
    painter.setRenderHint(
        QPainter.RenderHint.Antialiasing
    )

    painter.scale(1.28, 1.28)

    painter.setPen(Qt.PenStyle.NoPen)
    painter.setBrush(QColor(color))

    painter.drawRoundedRect(
        QRectF(3, 3, 94, 94),
        24, 24
    )

    painter.setBrush(QColor("#FFFFFF"))

    book = QPainterPath()
    book.moveTo(50, 42)
    book.cubicTo(37, 29, 24, 31, 19, 35)
    book.lineTo(19, 72)
    book.cubicTo(31, 67, 41, 69, 50, 77)
    book.cubicTo(59, 69, 69, 67, 81, 72)
    book.lineTo(81, 35)
    book.cubicTo(76, 31, 63, 29, 50, 42)
    book.closeSubpath()

    painter.drawPath(book)

    painter.setPen(QPen(QColor(color), 2.5))
    painter.drawLine(50, 44, 50, 75)

    painter.setPen(Qt.PenStyle.NoPen)

    heart = QPainterPath()
    heart.moveTo(50, 31)
    heart.cubicTo(32, 19, 43, 9, 50, 17)
    heart.cubicTo(57, 9, 68, 19, 50, 31)
    heart.closeSubpath()

    painter.drawPath(heart)
    painter.end()

    return QIcon(pixmap)