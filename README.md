<<<<<<< HEAD
# 🤚 Hand Gesture Assistant for Bedridden Patients

A real-time hand gesture detection system using Ultralytics YOLOv8 to assist patients who cannot verbally communicate their needs.

## 📋 Project Overview

This project uses YOLO (You Only Look Once) object detection to recognize hand gestures and map them to specific patient assistance messages. It's designed to help bedridden patients communicate their needs through predefined hand gestures:

- **Class 0**: 🚨 Emergency / Pain
- **Class 1**: 💧 I need water
- **Class 2**: 🚽 I want to go to restroom
- **Class 3**: 🍽️ I need food
- **Class 4**: 🛁 I need bath
- **Class 5**: 👕 I need to change dress

## 🛠️ Project Structure

```
YOLO8_PROJECT/
├── Dataset/                    # Training dataset
│   ├── data.yaml              # Dataset configuration
│   ├── train/                 # Training images and labels
│   ├── valid/                 # Validation images and labels
│   └── test/                  # Test images and labels
├── train.py                   # Training script
├── predict.py                 # Real-time gesture detection
├── gesture_message.py         # Gesture to message mapping
├── runs/                      # Training outputs (created after training)
└── .venv/                     # Virtual environment
```

## ⚙️ Setup Instructions

### 1. **Verify Virtual Environment**

Make sure your virtual environment is activated:

```bash
# Windows
.\.venv\Scripts\Activate.ps1

# Linux/Mac
source .venv/bin/activate
```

### 2. **Verify Dependencies**

Ensure ultralytics and required packages are installed:

```bash
pip list | grep ultralytics
```

If not installed:
```bash
pip install ultralytics opencv-python torch
```

## 🚀 Usage

### Step 1: Train the Model

Run the training script:

```bash
python train.py
```

**What this does:**
- Loads YOLOv8 nano model (`yolov8n.pt`)
- Trains on your hand gesture dataset for 50 epochs
- Applies online data augmentation with specified parameters:
  - Rotation: ±60 degrees
  - Horizontal flip: 50% probability
  - Vertical flip: 30% probability
  - Scale: 0.6
  - Translation: 15%
  - Perspective: 0.001
- Automatically uses GPU if available
- Saves best model to `runs/detect/gesture_model/weights/best.pt`

**Training Output:**
```
Epoch 1/50: 100%|██████████| ...
...
Training completed!
Best model saved at: runs/detect/gesture_model/weights/best.pt
```

**Training Time:** ~30-60 minutes (depending on GPU/dataset size)

### Step 2: Run Real-time Gesture Detection

After training completes, run the prediction script:

```bash
python predict.py
```

**What this does:**
- Loads the trained best model
- Accesses your webcam
- Detects hand gestures in real-time
- Displays bounding boxes around detected gestures
- Shows gesture name, confidence score, and assistance message
- Updates 24/7 with live camera feed

**On Screen Display:**
```
┌────────────────────────────────────┐
│ Emergency/Pain (95%)               │
│ 🚨 EMERGENCY / PAIN 🚨             │
│ Patient needs immediate assistance │
└────────────────────────────────────┘
```

**Controls:**
- Press `q` to exit the program

## 📊 File Descriptions

### **train.py**
Trains the YOLOv8 model for hand gesture recognition.

**Key Features:**
- Uses YOLOv8 nano model (lightweight, suitable for real-time inference)
- Configurable augmentation parameters
- Automatic GPU detection and usage
- Saves model checkpoint after training
- Early stopping to prevent overfitting

**Configuration Options:**
```python
epochs=50           # Training iterations
imgsz=640          # Input image size
batch=16           # Batch size (adjust for your GPU memory)
device=0           # GPU (0) or CPU ('cpu')
patience=10        # Early stopping patience
```

### **predict.py**
Real-time gesture detection from webcam feed.

**Key Features:**
- Loads trained best model
- Real-time webcam access
- Displays annotated video with bounding boxes
- Shows gesture name, confidence, and message overlay
- Automatic device selection (GPU/CPU)
- Graceful error handling

**Input:** Webcam video stream
**Output:** Annotated video with gesture predictions

### **gesture_message.py**
Maps gesture classes to patient assistance messages.

**Key Functions:**
- `get_message(gesture_class)` - Returns full message for a gesture
- `get_gesture_name(gesture_class)` - Returns gesture name
- `display_message(gesture_class, confidence)` - Returns formatted message

**Test the mapping:**
```bash
python gesture_message.py
```

This will display all gesture mappings.

## 💻 System Requirements

- **Python:** 3.8 or higher
- **GPU:** Optional (CUDA-capable GPU recommended for faster training)
- **Webcam:** Required for real-time detection
- **RAM:** Minimum 4GB (8GB+ recommended)
- **Disk Space:** ~2GB for model and training outputs

## 📈 Training Performance Monitoring

During training, loss metrics are displayed:
- **Loss (box):** Bounding box location accuracy
- **Loss (cls):** Class prediction accuracy
- **Loss (dfl):** Box dimension accuracy
- **Metrics:** mAP scores

All results are saved to: `runs/detect/gesture_model/`

## 🔧 Troubleshooting

### Model not found error
```
❌ Model not found at: runs/detect/gesture_model/weights/best.pt
```
**Solution:** Run `python train.py` first to train the model.

### Cannot access webcam
```
❌ Cannot access webcam. Please check your camera connection.
```
**Solution:**
- Check if camera is connected
- Verify no other application is using the camera
- Try: `python -c "import cv2; cap = cv2.VideoCapture(0); print(cap.isOpened())"`

### Out of Memory error during training
**Solution:** Reduce batch size in `train.py`:
```python
batch=8  # Reduce from 16
```

### Slow training
**Solution:** Ensure GPU is being used:
```python
device=0  # For GPU (first GPU)
```

## 🎯 Next Steps

1. **Optimize for your use case:** Collect more gesture samples for better accuracy
2. **Fine-tune:** Adjust augmentation parameters based on training results
3. **Deploy:** Convert model to ONNX/TensorFlow for mobile/edge deployment
4. **Integration:** Connect to alarm/notification system for alerts

## 📝 Notes

- The model uses YOLOv8 nano for fast inference (~2-5ms per frame)
- All augmentation happens online (no disk space used for augmented images)
- GPU acceleration is automatic if CUDA is available
- Press `q` key to exit prediction anytime
- Messages are customizable in `gesture_message.py`

## 📞 Support

For issues with:
- **YOLO/Training:** [Ultralytics Documentation](https://docs.ultralytics.com/)
- **OpenCV:** [OpenCV Documentation](https://docs.opencv.org/)
- **PyTorch:** [PyTorch Documentation](https://pytorch.org/docs/)

---

**Made with ❤️ for patient care and assistance.**
=======
# YOLO8_PROJECT
AI-Powered Hand Gesture Recognition for Bedridden Patient Monitoring and Assistance
>>>>>>> 4755a2cc2161acccc1bc3f854ce573b01a25e041
