from ultralytics import YOLO

# This loads your trained 'best.pt' file
try:
    model = YOLO('best.pt') 
    print("\n-------------------------------------------")
    print("Victory! The model is loaded locally.")
    print(f"Model version: {model.task}")
    print("-------------------------------------------")
except Exception as e:
    print(f"\nOops! Something went wrong: {e}")