import os
import cv2
from ultralytics import YOLO

# 1. Load the model
model = YOLO('best.pt')

# 2. UPDATE THIS LINE to bike_2.mp4
video_name = 'bike_2.mp4' 
video_path = os.path.join('.', video_name)

# 3. Define where to save the result
output_path = './output/video_results'

if not os.path.exists(video_path):
    print(f"❌ Error: Video file '{video_name}' not found!")
    print(f"I am looking in: {os.path.abspath('.')}")
    print(f"Files I see: {os.listdir('.')}")
else:
    print(f"🚀 Starting Detection on: {video_name}")
    
    # 4. Run Prediction
    # We added 'stream=True' to handle longer videos without crashing your RAM
    results = model.predict(
        source=video_path,
        conf=0.35,      # Lowered slightly to catch more helmets
        save=True,
        show=True,      # Watch it live
        project=output_path,
        name="bike_2_detection",
        stream=True,
        exist_ok=True
    )

    # This loop is required when using stream=True
    for r in results:
        pass 

    print("\n✅ bike_2.mp4 is finished!")
    cv2.destroyAllWindows()