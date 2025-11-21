import cv2
import torch
import numpy as np
from ultralytics import YOLO
from config import *


class DetectionEngine:
    def __init__(self):
        self.model = None
        self.device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
        self.load_model()

    def load_model(self):
        """Загружает YOLO модель через Ultralytics"""
        try:
            # Правильный способ загрузки YOLO модели
            self.model = YOLO(MODEL_PATH)
            self.model.to(self.device)
            print(f"YOLO model loaded successfully on {self.device}")

            # Тестовый прогон для компиляции модели
            dummy_input = torch.zeros(1, 3, 640, 640).to(self.device)
            _ = self.model(dummy_input)
            print("Model warm-up completed")

        except Exception as e:
            raise Exception(f"Failed to load YOLO model: {e}")

    def detect(self, frame):
        """Детектирует объекты на кадре"""
        if self.model is None:
            return []

        try:
            # Используем YOLO для инференса
            results = self.model(frame, verbose=False, conf=CONFIDENCE_THRESHOLD)

            detections = []

            for result in results:
                if result.boxes is not None:
                    boxes = result.boxes.cpu().numpy()

                    for box in boxes:
                        x1, y1, x2, y2 = box.xyxy[0]
                        conf = box.conf[0]
                        cls = box.cls[0]

                        width = x2 - x1
                        height = y2 - y1
                        center_x = (x1 + x2) / 2
                        center_y = (y1 + y2) / 2

                        detections.append({
                            'x': center_x,
                            'y': center_y,
                            'width': width,
                            'height': height,
                            'confidence': conf,
                            'class': int(cls)
                        })

            return detections

        except Exception as e:
            print(f"Detection error: {e}")
            return []