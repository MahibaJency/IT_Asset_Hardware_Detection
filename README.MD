# IT Asset Hardware Detection using YOLOv8

## Overview

IT Asset Hardware Detection is a computer vision project that detects common IT hardware components from images using the YOLOv8 object detection model. The project is trained on a custom dataset containing three classes:

- Monitor
- Keyboard
- Mouse

---
## Project Files

* `data.yaml` – Dataset configuration file containing dataset paths and class names.
* `train.py` – Python script for training the YOLOv8 model.
* `train.ipynb` – Jupyter Notebook version of the training workflow.
* `requirements.txt` – Required Python packages.

## Features

- Detects multiple IT hardware objects in a single image.
- Built using the YOLOv8 object detection framework.
- Streamlit web application for easy testing.
- Displays bounding boxes, class names, and confidence scores.
- Custom-trained model on a manually annotated dataset.

---

## Technologies Used

- Python
- YOLOv8 (Ultralytics)
- OpenCV
- Streamlit
- Google Colab
- Make Sense AI(for annotation)
- NumPy

---

## Dataset

The dataset consists of three object classes:

| Class | Description |
|--------|-------------|
| Monitor | Computer monitor |
| Keyboard | Computer keyboard |
| Mouse | Computer mouse |

## Dataset Structure

```text
dataset/
│
├── images/
│   ├── train/
│   │   ├── img1.jpg
│   │   ├── img2.jpg
│   │   └── ...
│   │
│   └── val/
│       ├── img101.jpg
│       └── ...
│
├── labels/
│   ├── train/
│   │   ├── img1.txt
│   │   ├── img2.txt
│   │   └── ...
│   │
│   └── val/
│       ├── img101.txt
│       └── ...
│
└── data.yaml
├── train.py
├── requirements.txt
├── README.md
└── venv/ or .venv/
```

### Dataset Preparation

1. Images were collected from various sources.
2. Images were manually annotated using Make Sense AI.
3. Dataset was exported in YOLO format.
4. The dataset was split into:
   - Training Set
   - Validation Set
   - Test Set

---

## Model Training

The model was trained using the Ultralytics YOLOv8 framework in Google Colab.

### Training Parameters

- Model: YOLOv8m
- Epochs: 50
- Image Size: 416 × 416
- Batch Size: 16

---

## Project Structure

```
IT_Asset_Hardware_Detection/
│
├── app.py                  # Streamlit application
├── best.pt                 # Trained YOLOv8 model
├── data.yaml               # Dataset configuration
├── train.ipynb             # Training notebook
├── requirements.txt        # Python dependencies
├── README.md               # Project documentation
├── assetclass/             # Dataset (optional)
└── .gitignore
```

---

## Requirements

- Python 3.10+
- Streamlit
- Ultralytics
- OpenCV
- NumPy
- Pillow
- Torch

## Installation

Install the required packages:

```bash
pip install -r requirements.txt
```

Run the script:

```bash
python train.py
```

---
## Running the Application

Start the Streamlit application.

```bash
streamlit run app.py
```

The application will open in your browser.

Upload an image containing IT hardware, and the model will display the detected objects with their confidence scores.

---

## Model Output

The model detects:

- Monitor
- Keyboard
- Mouse

For each detected object, it displays:

- Bounding Box
- Class Name
- Confidence Score

---

## Applications

- IT Asset Management
- Office Inventory Monitoring
- Computer Lab Equipment Detection
- Asset Verification
- Automated Hardware Inventory

---

## Future Improvements

- Add more hardware classes such as:
  - CPU
  - Laptop
  - Printer
  - Webcam
  - UPS
  - Router
  - Projector

- Real-time webcam detection.
- Video object detection.
- Integration with asset management systems.
- Cloud deployment.

---

## Results

The trained YOLOv8 model successfully detects IT hardware objects with good accuracy on custom test images. The model predicts object locations using bounding boxes along with confidence scores, making it suitable for basic IT asset detection applications.

---

## Author

**Mahiba Jency**

Bachelor of Engineering (Electronics and Communication Engineering)

Anna University Regional Campus Tirunelveli

---

## License

This project is developed for educational and academic purposes.

## Notes

* Ensure every image has a corresponding label file.
* Class indices in label files must match those defined in `data.yaml`.
* Adjust `epochs`, `batch_size`, and `imgsz` according to your hardware.
* Training results are saved in the `runs/detect/` directory by default.
* Use pretrained weights such as `yolov8n.pt`, `yolov8s.pt`, or `yolov8m.pt` for transfer learning.

