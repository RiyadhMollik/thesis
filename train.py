#!/usr/bin/env python3
import os

from ultralytics import YOLO


def env(name: str, default: str) -> str:
    return os.getenv(name, default)


def to_int(value: str, name: str) -> int:
    try:
        return int(value)
    except ValueError as exc:
        raise SystemExit(f"Invalid integer for {name}: {value}") from exc


if __name__ == "__main__":
    model_name = env("MODEL", "yolov8n-seg.pt")
    epochs = to_int(env("EPOCHS", "100"), "EPOCHS")
    batch = to_int(env("BATCH", "16"), "BATCH")
    imgsz = to_int(env("IMGSZ", "640"), "IMGSZ")
    device = env("DEVICE", "0")
    project = env("PROJECT", "runs/segment")
    name = env("NAME", "my_first_project_seg")
    data_yaml = os.path.join(os.getcwd(), "data.yaml")

    if not os.path.exists(data_yaml):
        raise SystemExit(f"Missing dataset config: {data_yaml}")

    model = YOLO(model_name)
    model.train(
        task="segment",
        data=data_yaml,
        epochs=epochs,
        imgsz=imgsz,
        batch=batch,
        device=device,
        project=project,
        name=name,
    )
