# tests/check_dataset.py

import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from ml_models.training.dataset_loader import load_data

train_data, val_data = load_data()

print("Classes:", train_data.class_indices)
print("Train samples:", train_data.samples)
print("Validation samples:", val_data.samples)