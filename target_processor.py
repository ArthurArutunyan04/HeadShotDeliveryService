import math
from config import *


class TargetProcessor:
    def __init__(self):
        self.previous_targets = []

    def select_best_target(self, detections, crosshair_pos):
        if not detections:
            return None

        best_target = None
        best_score = -999999

        for det in detections:
            target_score = self.calculate_target_score(det, crosshair_pos)

            if target_score > best_score:
                best_score = target_score
                best_target = det

        return best_target

    def calculate_target_score(self, detection, crosshair_pos):
        target_x, target_y = detection['x'], detection['y']

        distance_to_crosshair = math.sqrt(
            (crosshair_pos[0] - target_x) ** 2 +
            (crosshair_pos[1] - target_y) ** 2
        )

        target_size = detection['width'] * detection['height']

        confidence = detection['confidence']

        if distance_to_crosshair > FOV_LIMIT:
            return -999999

        distance_score = 1.0 / (distance_to_crosshair + 0.001)
        size_score = target_size * 0.01
        confidence_score = confidence * 10

        total_score = (
                distance_score * 0.5 +
                size_score * 0.3 +
                confidence_score * 0.2
        )

        return total_score

    def filter_valid_targets(self, detections):
        valid_detections = []

        for det in detections:
            if det['confidence'] < CONFIDENCE_THRESHOLD:
                continue

            valid_detections.append(det)

        return valid_detections