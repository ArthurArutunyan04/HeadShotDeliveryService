import time
import cv2
from screen_capture import ScreenCapturer
from detection_engine import DetectionEngine
from target_processor import TargetProcessor
from aim_controller import AimController
from input_simulator import InputSimulator
from utils import FPSCounter, draw_debug_info
import config  # Импортируем весь модуль config


class Aimbot:
    def __init__(self):
        print("Initializing Aimbot...")

        self.capturer = ScreenCapturer()
        print("Screen capturer initialized")

        self.detector = DetectionEngine()
        print("Detection engine initialized")

        self.target_processor = TargetProcessor()
        self.aim_controller = AimController()
        self.input_simulator = InputSimulator()
        self.fps_counter = FPSCounter()

        self.aimbot_active = False
        self.debug_mode = config.DEBUG_MODE  # Используем config. префикс

        print("Aimbot initialization completed!")

    def run(self):
        """Главный цикл аим-бота"""
        print("Aimbot starting...")
        print("Controls:")
        print(f"  {config.TOGGLE_AIMBOT_KEY} - Toggle aimbot")  # Используем config.
        print(f"  {config.EXIT_KEY} - Exit")  # Используем config.
        print(f"  Q - Close debug window")

        frame_count = 0

        try:
            while True:
                frame_count += 1

                # Проверка клавиш выхода
                if self.input_simulator.is_key_pressed(config.EXIT_KEY):  # Используем config.
                    print("Exit key pressed")
                    break

                # Переключение аимбота
                if self.input_simulator.is_key_pressed(config.TOGGLE_AIMBOT_KEY):  # Используем config.
                    self.aimbot_active = not self.aimbot_active
                    status = "ON" if self.aimbot_active else "OFF"
                    print(f"Aimbot: {status}")
                    time.sleep(0.2)  # Защита от двойного нажатия

                # Проверяем, активно ли окно CS
                if not self.capturer.is_window_active():
                    if frame_count % 100 == 0:  # Сообщаем раз в 100 кадров
                        print("CS 1.6 window is not active. Switch to the game...")
                    time.sleep(0.1)
                    continue

                # Захват кадра
                try:
                    frame = self.capturer.capture_frame()
                    crosshair_pos = self.capturer.get_screen_center()

                    # Пропускаем пустые кадры
                    if frame is None or frame.size == 0:
                        continue

                except Exception as e:
                    print(f"Capture error: {e}")
                    time.sleep(0.1)
                    continue

                # Детекция
                detections = self.detector.detect(frame)
                valid_targets = self.target_processor.filter_valid_targets(detections)

                # Прицеливание (только если активно окно и включен аимбот)
                if self.aimbot_active and valid_targets:
                    best_target = self.target_processor.select_best_target(
                        valid_targets, crosshair_pos
                    )

                    if best_target:
                        target_pos = (best_target['x'], best_target['y'])
                        aim_vector = self.aim_controller.calculate_aim_vector(
                            crosshair_pos, target_pos
                        )

                        if aim_vector:
                            self.input_simulator.aim_at_target(aim_vector)

                            # Вывод информации о цели (раз в 10 кадров)
                            if frame_count % 10 == 0:
                                print(f"Targeting: ({target_pos[0]:.1f}, {target_pos[1]:.1f})")

                # Отладочная информация
                fps = self.fps_counter.update()

                if self.debug_mode:
                    debug_frame = draw_debug_info(
                        frame, valid_targets, crosshair_pos, fps, self.aimbot_active
                    )
                    cv2.imshow("CS 1.6 Aimbot Debug", debug_frame)

                    # Выход по Q
                    if cv2.waitKey(1) & 0xFF == ord('q'):
                        break
                else:
                    time.sleep(1.0 / config.CAPTURE_FPS)  # Используем config.

                # Периодический вывод статуса
                if frame_count % 50 == 0 and self.aimbot_active:
                    print(f"Status: Running | FPS: {fps} | Targets: {len(valid_targets)}")

        except KeyboardInterrupt:
            print("\nShutting down by user...")
        except Exception as e:
            print(f"Error in main loop: {e}")
        finally:
            cv2.destroyAllWindows()
            print("Aimbot stopped")


if __name__ == "__main__":
    aimbot = Aimbot()
    aimbot.run()