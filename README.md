# AMS - Automated Monitoring System

A comprehensive face detection and recognition system built with Python, featuring multiple deep learning models and a Django web application for business use.

## Project Overview

This project provides state-of-the-art face detection and recognition capabilities using various deep learning frameworks:
- **MTCNN** - Multi-task Cascaded Convolutional Networks for face detection
- **YOLO** - Real-time face detection
- **DeepFace** - Face recognition and analysis
- **dlib** - Traditional face detection and recognition
- **OpenCV** - Computer vision operations and Haar Cascade detection

## Features

- ✅ Real-time face detection from images and video streams
- ✅ Face recognition and identification
- ✅ Image encoding for face comparison
- ✅ Multiple detection models (YOLO, MTCNN, dlib, Haar Cascade)
- ✅ Django web application for easy access
- ✅ Dataset management and encoding
- ✅ CUDA support for GPU acceleration

## Project Structure

```
├── Face Detection & Recognition Scripts
│   ├── face-detection.py          # Face detection implementation
│   ├── face-recognition.py        # Face recognition implementation
│   ├── face_rec.py                # Face recognition utilities
│   ├── yolo-face.py               # YOLO-based face detection
│   ├── mtcnn-code.py              # MTCNN-based detection
│   ├── DeepFace.py                # DeepFace integration
│   ├── dnn.py                     # Deep neural network code
│   └── dnn-model.py               # DNN model utilities
│
├── Data Processing
│   ├── dataset-encoding.py        # Encode face datasets
│   ├── imread.py                  # Image reading utilities
│   └── cuda.py                    # CUDA utilities
│
├── Models
│   ├── res10_300x300_ssd_iter_140000.caffemodel   # SSD face detection model
│   └── deploy.prototxt.txt                         # Model architecture definition
│
├── dlib/                          # dlib library for face detection
├── face_enc/                      # Encoded face data storage
├── Images/                        # Sample images and datasets
│   ├── Dataset/
│   ├── Farhat/
│   └── Shahab/
│
├── MyBusinessAMS/                 # Django web application
│   ├── manage.py                 # Django management
│   ├── myfirstapp/               # Main app
│   ├── templates/                # HTML templates
│   ├── static/                   # CSS, JS, images
│   └── utils.py                  # Utility functions
│
├── env/                           # Python virtual environment
├── requirements.txt               # Project dependencies
└── README.md                      # This file
```

## Installation

### Prerequisites
- Python 3.7 or higher
- pip package manager
- Virtual environment (recommended)
- CUDA Toolkit (optional, for GPU acceleration)

### Setup

1. **Clone or navigate to the project directory:**
   ```bash
   cd d:\Code\AMS
   ```

2. **Activate the virtual environment:**
   ```bash
   .\env\Scripts\Activate.ps1
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Face Detection

Run face detection on an image:
```bash
python face-detection.py
```

### Face Recognition

Recognize faces in images:
```bash
python face-recognition.py
```

### Encode Dataset

Create encodings for a face dataset:
```bash
python dataset-encoding.py
```

### Web Application

To run the Django web application:

```bash
cd MyBusinessAMS
python manage.py runserver
```

Then navigate to `http://localhost:8000` in your browser.

## Models Used

- **ResNet-10 SSD**: 300x300 face detection model
- **dlib**: Traditional face detection and recognition
- **MTCNN**: Multi-task Cascaded Convolutional Networks
- **YOLO**: Real-time object detection adapted for faces
- **Haar Cascade**: Classical cascade classifier

## Dependencies

Key packages (see `requirements.txt` for complete list):
- `opencv-python` - Computer vision
- `dlib` - Face detection and recognition
- `tensorflow` / `keras` - Deep learning
- `deepface` - Face analysis
- `torch` - PyTorch for neural networks
- `django` - Web framework
- `numpy` - Numerical computing
- `pillow` - Image processing

## Configuration

### Haar Cascade
The pre-trained Haar Cascade classifier is included:
- `haarcascade_frontalface_default.xml`

### Pre-trained Models
Models are stored in the `models/` directory:
- Deploy architecture: `deploy.prototxt.txt`
- Trained weights: `res10_300x300_ssd_iter_140000.caffemodel`

## GPU Acceleration

For CUDA support, ensure:
1. CUDA Toolkit installed on your system
2. cuDNN libraries available
3. Update `cuda.py` with your GPU settings

## Data Management

- **Raw Images**: Store in `Images/Dataset/`
- **Encoded Faces**: Generated in `face_enc/`
- **Model Weights**: Keep in `models/`

## License

See LICENSE file for details.

## Contributing

Pull requests and issues are welcome. For major changes, please open an issue first to discuss what you would like to change.

## Support

For issues or questions, please refer to the documentation in each module or create an issue in the project repository.

---

**Last Updated**: February 2026
