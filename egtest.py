from ultralytics import YOLO
import cv2

model = YOLO("best.pt")

img = cv2.imread("test.jpg")

results = model(img, show=True)