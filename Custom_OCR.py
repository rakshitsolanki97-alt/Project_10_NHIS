import cv2
import pytesseract
import csv
from pathlib import Path

# Project paths
PROJECT_DIR = Path("/content/drive/MyDrive/Custom_OCR_Project")
WEIGHTS_PATH = PROJECT_DIR / "models/yolov3_custom_final.weights"
RESULTS_DIR = PROJECT_DIR / "results"

RESULTS_DIR.mkdir(exist_ok=True)

print("Custom OCR Project Initialized")
print("Weights available:", WEIGHTS_PATH.exists())
print("Results folder:", RESULTS_DIR.exists())
