import mss
import numpy as np
import win32gui
import win32con
import cv2
from config import *


class ScreenCapturer:
    def __init__(self):
        self.hwnd = None
        self.sct = mss.mss()
        self.capture_region = None
        self.find_cs_window()

    def find_cs_window(self):
        """Находит окно CS 1.6 по разным возможным названиям"""
        window_names = [
            "Counter-Strike",  # Основное название
            "Half-Life",  # Альтернативное название
            "CS 1.6"  # Другое возможное название
        ]

        for window_name in window_names:
            self.hwnd = win32gui.FindWindow(None, window_name)
            if self.hwnd:
                print(f"CS 1.6 window found: '{window_name}'")
                break

        if not self.hwnd:
            # Попробуем найти по классу
            self.hwnd = win32gui.FindWindow("Valve001", None)
            if self.hwnd:
                print("CS 1.6 window found by class 'Valve001'")

        if not self.hwnd:
            self.list_all_windows()  # Покажем все окна для отладки
            raise Exception("CS 1.6 window not found! Make sure the game is running.")

        # Приводим окно на передний план
        try:
            win32gui.SetForegroundWindow(self.hwnd)
            print("CS 1.6 window brought to foreground")
        except:
            print("Warning: Could not bring CS 1.6 to foreground")

    def list_all_windows(self):
        """Выводит список всех окон для отладки"""
        print("\nAvailable windows:")

        def enum_windows_proc(hwnd, ctx):
            if win32gui.IsWindowVisible(hwnd):
                window_text = win32gui.GetWindowText(hwnd)
                if window_text:  # Показываем только окна с названием
                    class_name = win32gui.GetClassName(hwnd)
                    print(f"  '{window_text}' (Class: {class_name})")
            return True

        win32gui.EnumWindows(enum_windows_proc, None)

    def get_window_rect(self):
        """Получает размеры и позицию окна"""
        if not self.hwnd:
            self.find_cs_window()

        try:
            # Получаем прямоугольник клиентской области (исключает рамки)
            left, top, right, bottom = win32gui.GetClientRect(self.hwnd)
            left, top = win32gui.ClientToScreen(self.hwnd, (left, top))
            right, bottom = win32gui.ClientToScreen(self.hwnd, (right, bottom))

            # Если CAPTURE_REGION указан, используем его
            if CAPTURE_REGION:
                left += CAPTURE_REGION[0]
                top += CAPTURE_REGION[1]
                right = left + CAPTURE_REGION[2]
                bottom = top + CAPTURE_REGION[3]

            return {
                "left": left,
                "top": top,
                "width": right - left,
                "height": bottom - top
            }
        except Exception as e:
            print(f"Error getting window rect: {e}")
            # Fallback: используем GetWindowRect
            left, top, right, bottom = win32gui.GetWindowRect(self.hwnd)
            return {
                "left": left,
                "top": top,
                "width": right - left,
                "height": bottom - top
            }

    def capture_frame(self):
        """Захватывает текущий кадр из игры"""
        if not self.hwnd:
            self.find_cs_window()

        try:
            monitor = self.get_window_rect()

            # Проверяем, что размеры валидны
            if monitor["width"] <= 0 or monitor["height"] <= 0:
                raise Exception("Invalid window dimensions")

            screenshot = self.sct.grab(monitor)
            img = np.array(screenshot)

            # Конвертируем в BGR для OpenCV
            return cv2.cvtColor(img, cv2.COLOR_BGRA2BGR)

        except Exception as e:
            print(f"Capture error: {e}")
            # Возвращаем черный кадр как fallback
            return np.zeros((480, 640, 3), dtype=np.uint8)

    def get_screen_center(self):
        """Возвращает центр экрана (позиция прицела)"""
        rect = self.get_window_rect()
        return rect["width"] // 2, rect["height"] // 2

    def is_window_active(self):
        """Проверяет, активно ли окно CS 1.6"""
        if not self.hwnd:
            return False
        return win32gui.GetForegroundWindow() == self.hwnd