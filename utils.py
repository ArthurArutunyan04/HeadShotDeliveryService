import time
import cv2
import math


class FPSCounter:
    def __init__(self):
        self.start_time = time.time()
        self.frame_count = 0
        self.fps = 0

    def update(self):
        """Обновляет счетчик FPS"""
        self.frame_count += 1
        current_time = time.time()

        if current_time - self.start_time >= 1.0:
            self.fps = self.frame_count
            self.frame_count = 0
            self.start_time = current_time

        return self.fps


def draw_debug_info(frame, detections, crosshair_pos, fps, aimbot_active):
    """Отрисовывает отладочную информацию на кадре"""
    debug_frame = frame.copy()

    # Отрисовка прицела
    cv2.circle(debug_frame, crosshair_pos, 5, (0, 255, 0), 2)
    cv2.line(debug_frame,
             (crosshair_pos[0] - 15, crosshair_pos[1]),
             (crosshair_pos[0] + 15, crosshair_pos[1]),
             (0, 255, 0), 1)
    cv2.line(debug_frame,
             (crosshair_pos[0], crosshair_pos[1] - 15),
             (crosshair_pos[0], crosshair_pos[1] + 15),
             (0, 255, 0), 1)

    # Отрисовка детекций
    for det in detections:
        x, y = int(det['x']), int(det['y'])
        w, h = int(det['width']), int(det['height'])

        # Bounding box
        cv2.rectangle(debug_frame,
                      (x - w // 2, y - h // 2),
                      (x + w // 2, y + h // 2),
                      (0, 0, 255), 2)

        # Центр цели
        cv2.circle(debug_frame, (x, y), 3, (0, 0, 255), -1)

        # Confidence
        cv2.putText(debug_frame, f"{det['confidence']:.2f}",
                    (x - w // 2, y - h // 2 - 5),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 255), 1)

        # Линия от прицела к цели
        cv2.line(debug_frame, crosshair_pos, (x, y), (255, 0, 0), 1)

    # Статус аимбота
    status_color = (0, 255, 0) if aimbot_active else (0, 0, 255)
    status_text = f"AIMBOT: {'ON' if aimbot_active else 'OFF'} | FPS: {fps}"

    cv2.putText(debug_frame, status_text, (10, 30),
                cv2.FONT_HERSHEY_SIMPLEX, 0.7, status_color, 2)

    # Информация о детекциях
    detections_text = f"Targets: {len(detections)}"
    cv2.putText(debug_frame, detections_text, (10, 60),
                cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)

    # Разрешение кадра
    resolution_text = f"Resolution: {debug_frame.shape[1]}x{debug_frame.shape[0]}"
    cv2.putText(debug_frame, resolution_text, (10, 90),
                cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)

    return debug_frame


def calculate_distance(point1, point2):
    """Рассчитывает расстояние между двумя точками"""
    return math.sqrt((point1[0] - point2[0]) ** 2 + (point1[1] - point2[1]) ** 2)


def clamp(value, min_value, max_value):
    """Ограничивает значение в заданном диапазоне"""
    return max(min_value, min(value, max_value))