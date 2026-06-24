"""Transparent always-on-top pet overlay window."""

from PySide6.QtCore import QPoint, Qt
from PySide6.QtGui import QAction, QColor, QKeyEvent, QMouseEvent, QPainter, QPen, QPolygon
from PySide6.QtWidgets import QApplication, QMenu, QWidget

from screen_cat import config
from screen_cat.behavior import BehaviorController


class PetWindow(QWidget):
    """Small draggable transparent overlay that draws a placeholder cat."""

    def __init__(self) -> None:
        super().__init__()
        self._drag_offset: QPoint | None = None
        self.behavior = BehaviorController(self)
        self.behavior.updated.connect(self.update)

        self.setWindowTitle("Screen Cat Companion")
        self.setFixedSize(config.PET_WINDOW_WIDTH, config.PET_WINDOW_HEIGHT)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground, True)
        self.setAttribute(Qt.WidgetAttribute.WA_NoSystemBackground, True)
        self.setWindowFlags(
            Qt.WindowType.FramelessWindowHint
            | Qt.WindowType.WindowStaysOnTopHint
            | Qt.WindowType.Tool
        )

        self._move_to_start_position()
        self.behavior.start()

    def _move_to_start_position(self) -> None:
        screen = QApplication.primaryScreen()
        if screen is None:
            self.move(100, 100)
            return

        available = screen.availableGeometry()
        x = available.right() - self.width() - config.START_MARGIN_RIGHT
        y = available.bottom() - self.height() - config.START_MARGIN_BOTTOM
        self.move(max(available.left(), x), max(available.top(), y))

    def paintEvent(self, event) -> None:  # noqa: N802
        del event

        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing, True)

        bob = self.behavior.bob_offset
        body_color = QColor(76, 78, 88)
        accent_color = QColor(245, 186, 92)
        eye_color = QColor(22, 24, 28)
        blush_color = QColor(225, 124, 137, 170)

        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(body_color)

        # Body and head.
        painter.drawEllipse(28, 54 + bob, 88, 62)
        painter.drawEllipse(30, 24 + bob, 84, 76)

        # Ears.
        painter.drawPolygon(QPolygon([QPoint(42, 34 + bob), QPoint(53, 10 + bob), QPoint(65, 38 + bob)]))
        painter.drawPolygon(QPolygon([QPoint(78, 38 + bob), QPoint(92, 10 + bob), QPoint(103, 34 + bob)]))

        painter.setBrush(accent_color)
        painter.drawPolygon(QPolygon([QPoint(48, 33 + bob), QPoint(54, 20 + bob), QPoint(61, 36 + bob)]))
        painter.drawPolygon(QPolygon([QPoint(84, 36 + bob), QPoint(91, 20 + bob), QPoint(98, 33 + bob)]))

        # Face.
        painter.setBrush(eye_color)
        painter.drawEllipse(54, 56 + bob, 8, 10)
        painter.drawEllipse(82, 56 + bob, 8, 10)

        painter.setBrush(blush_color)
        painter.drawEllipse(43, 70 + bob, 12, 7)
        painter.drawEllipse(90, 70 + bob, 12, 7)

        pen = QPen(eye_color)
        pen.setWidth(2)
        painter.setPen(pen)
        painter.drawLine(71, 68 + bob, 71, 73 + bob)
        painter.drawArc(62, 69 + bob, 18, 14, 200 * 16, 120 * 16)
        painter.drawArc(70, 69 + bob, 18, 14, 220 * 16, 120 * 16)

        # Tail and paws.
        pen.setWidth(8)
        pen.setCapStyle(Qt.PenCapStyle.RoundCap)
        painter.setPen(pen)
        painter.drawArc(95, 72 + bob, 34, 34, 20 * 16, 220 * 16)

        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(QColor(50, 52, 60))
        painter.drawEllipse(43, 104 + bob, 20, 14)
        painter.drawEllipse(81, 104 + bob, 20, 14)

    def mousePressEvent(self, event: QMouseEvent) -> None:  # noqa: N802
        if event.button() == Qt.MouseButton.LeftButton:
            self._drag_offset = event.globalPosition().toPoint() - self.frameGeometry().topLeft()
            event.accept()
            return

        if event.button() == Qt.MouseButton.RightButton:
            self._show_context_menu(event.globalPosition().toPoint())
            event.accept()
            return

        super().mousePressEvent(event)

    def mouseMoveEvent(self, event: QMouseEvent) -> None:  # noqa: N802
        if self._drag_offset is not None and event.buttons() & Qt.MouseButton.LeftButton:
            self.move(event.globalPosition().toPoint() - self._drag_offset)
            event.accept()
            return

        super().mouseMoveEvent(event)

    def mouseReleaseEvent(self, event: QMouseEvent) -> None:  # noqa: N802
        if event.button() == Qt.MouseButton.LeftButton:
            self._drag_offset = None
            event.accept()
            return

        super().mouseReleaseEvent(event)

    def keyPressEvent(self, event: QKeyEvent) -> None:  # noqa: N802
        if event.key() == Qt.Key.Key_Escape:
            self.close()
            event.accept()
            return

        super().keyPressEvent(event)

    def closeEvent(self, event) -> None:  # noqa: N802
        self.behavior.stop()
        super().closeEvent(event)

    def _show_context_menu(self, global_position: QPoint) -> None:
        menu = QMenu(self)
        close_action = QAction("Close", self)
        close_action.triggered.connect(self.close)
        menu.addAction(close_action)
        menu.exec(global_position)
