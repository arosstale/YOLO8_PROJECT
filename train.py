"""
Hand Gesture Assistant - Training Script
Trains YOLO model for hand gesture recognition
"""

from ultralytics import YOLO
import torch

def main():
    # Check GPU availability
    device = 0 if torch.cuda.is_available() else "cpu"
    print(f"Using device: {'GPU' if device == 0 else 'CPU'}")

    # Load nano model
    model = YOLO("yolov8n.pt")

    # Train the model with augmentation parameters
    results = model.train(
        data="Dataset/data.yaml",
        epochs=50,
        imgsz=640,
        device=device,
        augment=True,  # Enable augmentation
        # Augmentation parameters
        degrees=60,          # Rotation
        fliplr=0.5,         # Horizontal flip probability
        flipud=0.3,         # Vertical flip probability
        scale=0.6,          # Scale augmentation
        translate=0.15,     # Translation
        perspective=0.001,  # Perspective transformation
        # Training parameters
        batch=16,           # Batch size (adjust based on GPU memory)
        patience=10,        # Early stopping patience
        verbose=True,
        save=True,
        project="runs/detect",
        name="gesture_model"
    )

    print("\nTraining completed!")
    print(f"Best model saved at: runs/detect/gesture_model/weights/best.pt")

if __name__ == "__main__":
    main()
