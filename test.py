from ultralytics import YOLO
import cv2

# Load your trained model
model = YOLO("runs/detect/train9/weights/best.pt")  # change trainX

# Test image path
image_path = "C:\\Users\\PRITHVI\\Downloads\\without_helmet.jpg"  # put any helmet image here

results = model(image_path)

for result in results:
    annotated_frame = result.plot()
    cv2.imshow("Helmet Detection", annotated_frame)
    cv2.waitKey(0)
    cv2.destroyAllWindows()