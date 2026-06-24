"""Cursor tracking placeholder for later milestones."""

from PySide6.QtCore import QPoint
from PySide6.QtGui import QCursor


def current_cursor_position() -> QPoint:
    """Return the global cursor position."""

    return QCursor.pos()
