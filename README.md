🪖 Helmet Detection using YOLOv8

 # Helmet Detection Using YOLOv8

## Project Overview

This project is a **Helmet Detection System** built using **YOLOv8 and Python**.
The model detects whether a person is wearing a helmet using **computer vision and deep learning** techniques.

This system can work with:

* Images
* Videos
* Live webcam feed

The project can be useful for **traffic monitoring and safety enforcement systems**.

---

## Features

* Real-time helmet detection
* Supports image, video, and webcam input
* Uses YOLOv8 object detection model
* Simple and lightweight implementation
* Custom dataset training

---

## Technologies Used

* Python
* YOLOv8 (Ultralytics)
* OpenCV
* PyTorch
* NumPy

---

## Project Structure

Helmet_Detection_Using_Yolo
│
├── data.yaml          # Dataset configuration
├── train.py           # Model training script
├── test.py            # Image testing script
├── web_cam.py         # Real-time webcam detection
├── README.md          # Project documentation

---

## Installation

1. Clone the repository

git clone https://github.com/prithvisunil07-art/Helmet_Detection_Using_Yolo.git

2. Navigate to the project folder

cd Helmet_Detection_Using_Yolo

3. Install required libraries

pip install ultralytics
pip install opencv-python

---

## Training the Model

Run the training script:

python train.py

The model will train using the dataset specified in `data.yaml`.

---

## Testing the Model

To test the model on an image:

python test.py

---

## Real-Time Detection

Run the webcam detection:

python web_cam.py

This will open your webcam and detect helmets in real time.

---

## Applications

* Traffic safety monitoring
* Smart city surveillance
* Construction site safety
* AI-based law enforcement systems

---

## Future Improvements

* Add helmet color detection
* Deploy as a web application
* Improve model accuracy with larger datasets
* Integrate with CCTV systems

---

## Author

Prithvi Sunil

BSc Physics | Data Science & AI/ML Enthusiast
