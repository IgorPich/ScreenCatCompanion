"""Minimal behavior loop for the first visible MVP."""

from PySide6.QtCore import QObject, QTimer, Signal

from screen_cat import config
from screen_cat.personality import PersonalityState


class BehaviorController(QObject):
    """Drives a tiny idle animation without adding complex behavior yet."""

    updated = Signal()

    def __init__(self, parent: QObject | None = None) -> None:
        super().__init__(parent)
        self.state = PersonalityState.IDLE
        self._tick = 0
        self._timer = QTimer(self)
        self._timer.setInterval(config.ANIMATION_TICK_MS)
        self._timer.timeout.connect(self._on_tick)

    @property
    def bob_offset(self) -> int:
        """Return a small vertical offset used for breathing animation."""

        phase = self._tick % 20
        if phase < 5:
            return 0
        if phase < 10:
            return -config.BREATHING_AMPLITUDE
        if phase < 15:
            return -config.BREATHING_AMPLITUDE // 2
        return 0

    def start(self) -> None:
        self._timer.start()

    def stop(self) -> None:
        self._timer.stop()

    def _on_tick(self) -> None:
        self._tick += 1
        self.updated.emit()
