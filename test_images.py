import os
from ultralytics import YOLO

# 1. Load the model from your current folder
model = YOLO('best.pt')

# 2. Point to the 'test' folder you just moved into C:\BIKE HELMET DETECTION
# We use '.' to mean "the folder this script is currently in"
source_path = os.path.join('.', 'test')

# 3. Set where the results should go
output_path = os.path.join('.', 'output')

print(f"Searching for images in: {os.path.abspath(source_path)}")

if os.path.exists(source_path):
    results = model.predict(
        source=source_path,
        conf=0.5,
        project=output_path,
        name="predicted_images",
        save=True,
        exist_ok=True
    )
    print("✅ Detect Completed!")
    print(f"Results are here: {os.path.abspath(os.path.join(output_path, 'predicted_images'))}")
else:
    print("❌ Still can't find the 'test' folder!")
    print("Please make sure the 'test' folder is inside C:\\BIKE HELMET DETECTION")