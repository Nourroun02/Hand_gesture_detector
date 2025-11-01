# Hand Gesture Detector with Visual Effects

A real-time hand gesture detection application that uses OpenCV and MediaPipe to detect hand landmarks and apply different visual effects based on the number of fingers raised.

## 🎯 Features

- **Real-time hand detection** using MediaPipe
- **Visual effects** based on finger count:
  - **0 fingers** → Normal camera view
  - **1 finger** → Blur filter (auto-screenshot when entering)
  - **2 fingers** → Warm color tint filter (auto-screenshot when entering)
  - **3 fingers** → Grayscale filter (auto-screenshot when entering)
  - **4 fingers** → Cartoon/sketch effect (auto-screenshot when entering)
  - **5 fingers** → Capture screenshot while on a filter
- **Smart screenshot**: Automatically captures when entering any filter
- **Smooth transitions** with frame stabilization to avoid flickering
- **Clean, modular code** with comprehensive comments
- **Easy to quit** by pressing 'q'

## 📋 Prerequisites

- Python 3.7 or higher
- Webcam/camera connected to your computer
- pip (Python package manager)

## 🚀 Installation

1. **Clone or download this project** to your local machine

2. **Create a virtual environment (recommended)**:
   ```bash
   python -m venv venv
   ```
   
   On Windows:
   ```bash
   venv\Scripts\activate
   ```
   
   On Mac/Linux:
   ```bash
   source venv/bin/activate
   ```

3. **Install required packages**:
   ```bash
   pip install -r requirements.txt
   ```

## 🎮 Usage

1. **Activate your virtual environment** (if using one)

2. **Run the program**:
   ```bash
   python hand_gesture_detector.py
   ```

3. **Show your hand** to the camera and raise:
   - **0 fingers** for normal view
   - **1 finger** for blur effect (screenshot auto-saves)
   - **2 fingers** for color filter (screenshot auto-saves)
   - **3 fingers** for grayscale (screenshot auto-saves)
   - **4 fingers** for cartoon effect (screenshot auto-saves)
   - **5 fingers** to manually capture screenshot while viewing a filter

4. **Press 'q'** to quit the program

## 🎨 How It Works

The application uses **MediaPipe Hands** to detect hand landmarks in real-time. It counts the number of raised fingers by comparing the positions of finger tip landmarks with their corresponding PIP (Proximal Interphalangeal) joints.

To ensure smooth transitions and avoid flickering, the program uses a frame stabilization technique that averages the finger count over the last 5 frames before applying an effect.

### Visual Effects

1. **Blur Filter**: Gaussian blur with a 21x21 kernel
2. **Color Filter**: Warm/red tint by adjusting RGB channels
3. **Grayscale**: Monochrome conversion
4. **Cartoon Effect**: Combines edge detection with color quantization
5. **Smart Screenshot**: Automatically captures when entering any filter (1-4 fingers) or manually when showing 5 fingers while on a filter

## 🛠️ Technical Details

- **OpenCV**: Computer vision library for image processing
- **MediaPipe**: Google's framework for building perception pipelines
- **NumPy**: Numerical operations for image manipulation

## 📝 Notes

- The application detects only **one hand** at a time (right or left)
- Works best with good lighting conditions
- Keep your hand clearly visible in the camera frame
- Screenshots are saved in the project directory with timestamps



### Packages installation fails
- Make sure you're using Python 3.7 or higher
- Try upgrading pip: `python -m pip install --upgrade pip`
- If you encounter issues with specific versions, you can try:
  ```bash
  pip install opencv-python mediapipe numpy
  ```

### Hand not detected
- Ensure good lighting conditions
- Keep your hand fully visible within the camera frame
- Hold your hand steady for a moment

## 📄 License

This project is open source and available for educational purposes.

## 🤝 Contributing

Feel free to fork this project and add more features like:
- Additional visual effects
- Multiple hand detection
- Gesture recognition (beyond finger counting)
- Custom filters and effects

## Acknowledgments

- OpenCV community
- Google MediaPipe team
- All open-source contributors

---


