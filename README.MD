# YOLOv8 Custom Training

A minimal project for training a YOLOv8 object detection model on a custom dataset.

## Project Files

* `data.yaml` – Dataset configuration file containing dataset paths and class names.
* `train.py` – Python script for training the YOLOv8 model.
* `train.ipynb` – Jupyter Notebook version of the training workflow.
* `requirements.txt` – Required Python packages.

---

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

# Installation

Install the required packages:

```bash
pip install -r requirements.txt
```

Run the script:

```bash
python train.py
```

---

## Training Using Notebook

Open and execute:

```bash
jupyter notebook train.ipynb
```

Run all cells sequentially.

---

## Notes

* Ensure every image has a corresponding label file.
* Class indices in label files must match those defined in `data.yaml`.
* Adjust `epochs`, `batch_size`, and `imgsz` according to your hardware.
* Training results are saved in the `runs/detect/` directory by default.
* Use pretrained weights such as `yolov8n.pt`, `yolov8s.pt`, or `yolov8m.pt` for transfer learning.
