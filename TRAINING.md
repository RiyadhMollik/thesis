# YOLOv8 Segmentation Training

This dataset is already in YOLOv8 segmentation format.

## 1) Install Ultralytics

Use a Python environment with `pip`, then run:

```bash
python3 -m pip install ultralytics
```

## 2) Train

From this folder (`/root/thesis`):

```bash
./train_seg.sh
```

Equivalent direct command:

```bash
python3 train.py
```

Common overrides:

```bash
EPOCHS=150 BATCH=8 MODEL=yolov8s-seg.pt ./train_seg.sh
```

## 3) Outputs

Training artifacts are saved under:

- `runs/segment/my_first_project_seg/`
- Best weights: `runs/segment/my_first_project_seg/weights/best.pt`

## 4) Quick validation

Use the `yolo` CLI (installed with Ultralytics):

```bash
yolo val task=segment model=runs/segment/my_first_project_seg/weights/best.pt data=/root/thesis/data.yaml
```
