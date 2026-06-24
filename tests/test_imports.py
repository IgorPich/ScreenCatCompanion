from screen_cat import __version__
from screen_cat.config import PET_WINDOW_HEIGHT, PET_WINDOW_WIDTH
from screen_cat.personality import PersonalityState


def test_package_imports() -> None:
    assert __version__ == "0.1.0"
    assert PET_WINDOW_WIDTH > 0
    assert PET_WINDOW_HEIGHT > 0
    assert PersonalityState.IDLE.value == "idle"
