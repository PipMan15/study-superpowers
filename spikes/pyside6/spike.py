"""Study Pet — UI stack spike A: PySide6 (throwaway spike, task 1.1, Sprint 1).

Question this spike answers: can PySide6 draw a *pet* window on Windows —
frameless, transparent, always-on-top, not stealing focus — with a sprite and a
speech bubble showing a question + four clickable answers (a-d)?

Run:  .venv\\Scripts\\python.exe spike.py     (Esc or right-click to quit)
"""

from __future__ import annotations

import time

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QApplication,
    QFrame,
    QLabel,
    QPushButton,
    QVBoxLayout,
    QWidget,
)

T0 = time.perf_counter()

QUESTION = "Apakah singkatan bagi UHF RFID?"
OPTIONS = {
    "a": "Ultra High Frequency",
    "b": "Universal High Frequency",
    "c": "Ultra High Fidelity",
    "d": "Unified High Frequency",
}
ANSWER = "a"


def elapsed() -> str:
    return f"{time.perf_counter() - T0:.2f}s"


class Pet(QWidget):
    """Frameless, translucent, always-on-top window with sprite + quiz bubble."""

    def __init__(self) -> None:
        super().__init__()
        self._drag_offset = None
        self._shown = False

        # The window flags are what make it a "pet" window:
        #   FramelessWindowHint      -> no title bar / borders
        #   WindowStaysOnTopHint     -> always above other windows
        #   Tool                     -> no taskbar button
        # WA_TranslucentBackground  -> the corners outside the bubble stay transparent
        # WA_ShowWithoutActivating  -> showing it does not steal keyboard focus
        self.setWindowFlags(
            Qt.FramelessWindowHint | Qt.WindowStaysOnTopHint | Qt.Tool
        )
        self.setAttribute(Qt.WA_TranslucentBackground)
        self.setAttribute(Qt.WA_ShowWithoutActivating)
        self.setFixedSize(360, 330)
        self._build_ui()
        self._apply_style()

    # ---------------------------------------------------------------- UI ----
    def _build_ui(self) -> None:
        layout = QVBoxLayout(self)
        layout.setContentsMargins(10, 10, 10, 10)
        layout.setSpacing(6)

        # Placeholder sprite (a real pet will use a sprite sheet/animation).
        self.sprite = QLabel("\U0001F431")
        self.sprite.setAlignment(Qt.AlignHCenter | Qt.AlignBottom)
        self.sprite.setStyleSheet("font-size: 56px; background: transparent;")
        self.sprite.setFixedHeight(76)
        layout.addWidget(self.sprite)

        # Speech bubble.
        self.bubble = QFrame(objectName="bubble")
        bubble_layout = QVBoxLayout(self.bubble)
        bubble_layout.setContentsMargins(14, 12, 14, 12)
        bubble_layout.setSpacing(6)

        question = QLabel(QUESTION, objectName="question")
        question.setWordWrap(True)
        bubble_layout.addWidget(question)

        self.buttons: dict[str, QPushButton] = {}
        for letter, text in OPTIONS.items():
            btn = QPushButton(f"{letter}.  {text}")
            btn.setCursor(Qt.PointingHandCursor)
            btn.clicked.connect(lambda checked=False, l=letter: self.answer(l))
            bubble_layout.addWidget(btn)
            self.buttons[letter] = btn

        self.feedback = QLabel("", objectName="feedback")
        self.feedback.setVisible(False)
        bubble_layout.addWidget(self.feedback)

        layout.addWidget(self.bubble)
        layout.addStretch(1)

    def _apply_style(self) -> None:
        self.setStyleSheet(
            """
            QFrame#bubble {
                background: #FFFFFF;
                border: 1px solid #E6E1D8;
                border-radius: 16px;
            }
            QLabel#question {
                font-size: 13px;
                font-weight: 600;
                color: #2C3242;
                background: transparent;
            }
            QPushButton {
                text-align: left;
                padding: 6px 10px;
                border: 1px solid #EDE8DF;
                border-radius: 9px;
                background: #FCFBF8;
                font-size: 12px;
                color: #2C3242;
            }
            QPushButton:hover { border-color: #4F46E5; }
            QPushButton:disabled { color: #9AA1B1; }
            QLabel#feedback {
                font-size: 12px;
                font-weight: 700;
                background: transparent;
            }
            """
        )

    # ----------------------------------------------------------- behaviour ----
    def answer(self, letter: str) -> None:
        correct = letter == ANSWER
        print(f"[{elapsed()}] click letter={letter} correct={correct}", flush=True)
        self.feedback.setText(
            f"Betul! ({letter})" if correct else f"Salah — jawapan {ANSWER}"
        )
        self.feedback.setStyleSheet(
            "color: #16A34A;" if correct else "color: #DC2626;"
        )
        self.feedback.setVisible(True)
        for btn in self.buttons.values():
            btn.setEnabled(False)

    # dragging the frameless window
    def mousePressEvent(self, event) -> None:
        if event.button() == Qt.LeftButton:
            self._drag_offset = event.globalPosition().toPoint() - self.frameGeometry().topLeft()
        elif event.button() == Qt.RightButton:
            self.close()

    def mouseMoveEvent(self, event) -> None:
        if self._drag_offset is not None:
            self.move(event.globalPosition().toPoint() - self._drag_offset)

    def mouseReleaseEvent(self, event) -> None:
        self._drag_offset = None

    def keyPressEvent(self, event) -> None:
        if event.key() == Qt.Key_Escape:
            self.close()

    def showEvent(self, event) -> None:
        super().showEvent(event)
        if not self._shown:
            self._shown = True
            print(f"[{elapsed()}] window shown (first paint)", flush=True)


if __name__ == "__main__":
    app = QApplication([])
    pet = Pet()
    pet.show()
    raise SystemExit(app.exec())
