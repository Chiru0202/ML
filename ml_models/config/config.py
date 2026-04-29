import os

# Base paths
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Model path (UPDATED)
MODEL_PATH = os.path.join(BASE_DIR, "model", "xray_model.keras")

# Dataset paths
TRAIN_DIR = "dataset/xray/train"
VAL_DIR = "dataset/xray/val"

# Image settings
IMG_SIZE = (224, 224)
BATCH_SIZE = 32

# Classes
CLASS_NAMES = ["NORMAL", "PNEUMONIA"]

# Training params
EPOCHS = 10