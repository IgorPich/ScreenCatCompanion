"""Application entry point for Screen Cat Companion."""

import sys

from PySide6.QtWidgets import QApplication

from screen_cat.pet_window import PetWindow


def main() -> int:
    app = QApplication(sys.argv)
    app.setApplicationName("Screen Cat Companion")

    pet = PetWindow()
    pet.show()

    return app.exec()


if __name__ == "__main__":
    raise SystemExit(main())
