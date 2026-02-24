"""
Floating Arrow Pad - Always-on-top virtual keyboard overlay.
Sends arrow keys, Escape, Enter, and number keys to the focused window without stealing focus.
"""

import sys
import ctypes
from PyQt6.QtWidgets import (
    QApplication, QWidget, QPushButton, QGridLayout,
    QSystemTrayIcon, QMenu,
)
from PyQt6.QtCore import Qt, QTimer
from PyQt6.QtGui import QFont, QIcon, QPixmap, QPainter, QColor

# --- Win32 keystroke injection ---
KEYEVENTF_EXTENDEDKEY = 0x0001
KEYEVENTF_KEYUP = 0x0002

VK_UP = 0x26
VK_DOWN = 0x28
VK_LEFT = 0x25
VK_RIGHT = 0x27
VK_ESCAPE = 0x1B
VK_RETURN = 0x0D
VK_1 = 0x31
VK_2 = 0x32
VK_3 = 0x33
VK_4 = 0x34
VK_5 = 0x35
VK_6 = 0x36

EXTENDED_KEYS = {VK_UP, VK_DOWN, VK_LEFT, VK_RIGHT}

user32 = ctypes.windll.user32


def send_key(vk_code):
    scan = user32.MapVirtualKeyW(vk_code, 0)
    flags_down = KEYEVENTF_EXTENDEDKEY if vk_code in EXTENDED_KEYS else 0
    flags_up = flags_down | KEYEVENTF_KEYUP
    user32.keybd_event(vk_code, scan, flags_down, 0)
    user32.keybd_event(vk_code, scan, flags_up, 0)


def send_key_twice(vk_code):
    send_key(vk_code)
    QTimer.singleShot(80, lambda: send_key(vk_code))


BUTTON_STYLE = """
    QPushButton {
        background-color: #2d2d2d;
        color: #e0e0e0;
        border: 1px solid #555;
        border-radius: 6px;
        font-size: 14px;
        font-weight: bold;
        padding: 2px;
    }
    QPushButton:hover {
        background-color: #3a3a3a;
        border-color: #888;
    }
    QPushButton:pressed {
        background-color: #505050;
    }
"""


def make_icon():
    pix = QPixmap(64, 64)
    pix.fill(QColor(0, 0, 0, 0))
    p = QPainter(pix)
    p.setBrush(QColor("#4a9eff"))
    p.setPen(Qt.PenStyle.NoPen)
    p.drawRoundedRect(0, 0, 64, 64, 12, 12)
    p.setPen(QColor("white"))
    p.setFont(QFont("Segoe UI", 30, QFont.Weight.Bold))
    p.drawText(pix.rect(), Qt.AlignmentFlag.AlignCenter, "^")
    p.end()
    return QIcon(pix)


class ArrowPad(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowFlags(
            Qt.WindowType.FramelessWindowHint
            | Qt.WindowType.WindowStaysOnTopHint
            | Qt.WindowType.WindowDoesNotAcceptFocus
        )
        self.setAttribute(Qt.WidgetAttribute.WA_ShowWithoutActivating)

        self.setFixedSize(220, 310)
        self.setStyleSheet("background-color: #1e1e1e; border-radius: 10px;")
        self.setWindowTitle("Arrow Pad")

        layout = QGridLayout()
        layout.setSpacing(4)
        layout.setContentsMargins(8, 8, 8, 8)

        # Row 0: numbers 1-3
        layout.addWidget(self._make_btn("1", lambda: send_key(VK_1)), 0, 0)
        layout.addWidget(self._make_btn("2", lambda: send_key(VK_2)), 0, 1)
        layout.addWidget(self._make_btn("3", lambda: send_key(VK_3)), 0, 2)

        # Row 1: numbers 4-6
        layout.addWidget(self._make_btn("4", lambda: send_key(VK_4)), 1, 0)
        layout.addWidget(self._make_btn("5", lambda: send_key(VK_5)), 1, 1)
        layout.addWidget(self._make_btn("6", lambda: send_key(VK_6)), 1, 2)

        # Row 2: Up arrow
        layout.addWidget(self._make_btn("^", lambda: send_key(VK_UP)), 2, 1)

        # Row 3: Left, Down, Right
        layout.addWidget(self._make_btn("<", lambda: send_key(VK_LEFT)), 3, 0)
        layout.addWidget(self._make_btn("v", lambda: send_key(VK_DOWN)), 3, 1)
        layout.addWidget(self._make_btn(">", lambda: send_key(VK_RIGHT)), 3, 2)

        # Row 4: Esc, Enter, Esc x2
        layout.addWidget(self._make_btn("Esc", lambda: send_key(VK_ESCAPE)), 4, 0)
        layout.addWidget(self._make_btn("Enter", lambda: send_key(VK_RETURN)), 4, 1)
        layout.addWidget(self._make_btn("Esc x2", lambda: send_key_twice(VK_ESCAPE)), 4, 2)

        # Row 5: close button
        btn_close = self._make_btn("X", self.close)
        btn_close.setFixedSize(28, 28)
        btn_close.setStyleSheet(
            BUTTON_STYLE.replace("#2d2d2d", "#8b0000").replace("#3a3a3a", "#a00000")
        )
        layout.addWidget(btn_close, 5, 2, alignment=Qt.AlignmentFlag.AlignRight)

        self.setLayout(layout)
        self._drag_pos = None

    def _make_btn(self, text, callback):
        btn = QPushButton(text)
        btn.setFixedHeight(40)
        btn.setStyleSheet(BUTTON_STYLE)
        btn.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        btn.setFont(QFont("Segoe UI", 12, QFont.Weight.Bold))
        btn.clicked.connect(callback)
        return btn

    def mousePressEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            self._drag_pos = event.globalPosition().toPoint() - self.frameGeometry().topLeft()
            event.accept()

    def mouseMoveEvent(self, event):
        if self._drag_pos is not None and event.buttons() & Qt.MouseButton.LeftButton:
            self.move(event.globalPosition().toPoint() - self._drag_pos)
            event.accept()

    def mouseReleaseEvent(self, event):
        self._drag_pos = None


if __name__ == "__main__":
    app = QApplication(sys.argv)
    icon = make_icon()
    app.setWindowIcon(icon)

    pad = ArrowPad()
    pad.setWindowIcon(icon)

    # System tray
    tray = QSystemTrayIcon(icon, app)
    tray_menu = QMenu()
    show_action = tray_menu.addAction("Show / Hide")
    show_action.triggered.connect(lambda: pad.setVisible(not pad.isVisible()))
    quit_action = tray_menu.addAction("Quit")
    quit_action.triggered.connect(app.quit)
    tray.setContextMenu(tray_menu)
    tray.setToolTip("Arrow Pad")
    tray.activated.connect(lambda reason: pad.setVisible(not pad.isVisible())
                           if reason == QSystemTrayIcon.ActivationReason.Trigger else None)
    tray.show()

    # Position bottom-right
    screen = app.primaryScreen().geometry()
    pad.move(screen.width() - 250, screen.height() - 380)
    pad.show()

    sys.exit(app.exec())
