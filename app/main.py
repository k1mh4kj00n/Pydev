from pathlib import Path
import sys
from PySide6.QtWidgets import QApplication


# Allow running as script (`python app/main.py`) by ensuring project root on sys.path
ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

# Ensure Qt resources are registered
from app.resources import resources_rc  # noqa: F401

from app.view import main_window


def main():
    app = QApplication()
    window = main_window.MainWindow()
    window.show()
    app.exec()


if __name__ == "__main__":
    main()
