import win32api
import win32con
import time
from config import *


class InputSimulator:
    def __init__(self):
        self.is_aiming = False

    def move_mouse(self, dx, dy):
        win32api.mouse_event(
            win32con.MOUSEEVENTF_MOVE,
            int(dx),
            int(dy),
            0, 0
        )

    def aim_at_target(self, target_delta):
        if target_delta is None:
            return

        dx, dy = target_delta

        steps = MOUSE_MOVE_STEPS
        for i in range(steps):
            step_dx = dx / steps
            step_dy = dy / steps

            self.move_mouse(step_dx, step_dy)
            time.sleep(MOUSE_DELAY)

    def is_key_pressed(self, key_name):
        virtual_key = getattr(win32con, f"VK_{key_name}")
        return win32api.GetAsyncKeyState(virtual_key) & 1