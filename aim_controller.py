import math
import random
from config import *


class AimController:
    def __init__(self):
        self.smooth_factor = SMOOTH_FACTOR
        self.fov_limit = FOV_LIMIT

    def calculate_aim_vector(self, current_pos, target_pos):
        dx = target_pos[0] - current_pos[0]
        dy = target_pos[1] - current_pos[1]

        distance = math.sqrt(dx ** 2 + dy ** 2)
        if distance > self.fov_limit:
            return None

        smooth_dx = dx * (1 - self.smooth_factor)
        smooth_dy = dy * (1 - self.smooth_factor)

        return smooth_dx, smooth_dy

    def should_engage_target(self, target, distance):
        return distance < MAX_TARGET_DISTANCE