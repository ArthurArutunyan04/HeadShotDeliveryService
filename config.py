# Настройки аим-бота
MODEL_PATH = "runs/detect/cs16_head_detector/weights/best.pt"
CS_WINDOW_NAME = "Counter-Strike"

# Настройки захвата экрана
CAPTURE_FPS = 60
CAPTURE_REGION = None  # None = полное окно, или (x, y, width, height)

# Настройки детекции
CONFIDENCE_THRESHOLD = 0.6
NMS_THRESHOLD = 0.4

# Настройки прицеливания
SMOOTH_FACTOR = 0.7
FOV_LIMIT = 300
MAX_TARGET_DISTANCE = 1000

# Горячие клавиши
TOGGLE_AIMBOT_KEY = "F2"
EXIT_KEY = "F4"

# Настройки мыши
MOUSE_MOVE_STEPS = 3
MOUSE_DELAY = 0.001

# Отладка
DEBUG_MODE = True
SHOW_DETECTIONS = True