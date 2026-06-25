# 🏍️ Bike Helmet Detection using YOLOv8

## 📌 Overview

This project detects whether a motorcycle rider is wearing a helmet using a YOLOv8 object detection model. It can process images and videos and display the detection results with bounding boxes.

---

## 🚀 Features

- Helmet detection using YOLOv8
- Image detection
- Video detection
- GUI support
- Pre-trained custom model (`best.pt`)
- Real-time prediction visualization

---

## 🛠️ Tech Stack

- Python
- YOLOv8 (Ultralytics)
- OpenCV
- Tkinter
- PyTorch

---

## 📂 Project Structure

```
Bike-Helmet-Detection/
│
├── best.pt
├── detect_video.py
├── gui.py
├── test_images.py
├── test_model.py
├── check_model.py
├── egtest.py
├── .gitignore
├── README.md
└── requirements.txt
```

---

## ⚙️ Installation

Clone the repository

```bash
git clone https://github.com/Vedanttt466/bike-helmet-detection.git
```

Go into the project

```bash
cd bike-helmet-detection
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run the application

```bash
python gui.py
```

---

## 📊 Model

- Model: YOLOv8
- Framework: Ultralytics
- Weights: `best.pt`

---

## 📸 Results

The model successfully detects:

- Rider wearing helmet ✅
- Rider without helmet ❌

---

## 👨‍💻 Author

**Vedant Hatpale**

GitHub: https://github.com/Vedanttt466