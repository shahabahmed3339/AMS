import cv2
from deepface import DeepFace

backends = ['opencv', 'ssd', 'dlib', 'mtcnn', 'retinaface']
models = ["VGG-Face", "Facenet", "Facenet512", "OpenFace", "DeepFace", "DeepID", "ArcFace", "Dlib"]
webcam = cv2.VideoCapture(0)
img_id = 0

while True:

    try:
        img_id+=1
        check, frame = webcam.read()

        # face = DeepFace.find(img_path=frame, db_path='Images/Dataset/', model_name='Dlib')
        # print(face.identity)
        face = DeepFace.detectFace(img_path=frame, detector_backend=backends[2])
        cv2.imshow("DeepFace", face)
        
        key = cv2.waitKey(1)
        
        if key == 27:
            webcam.release()
            cv2.destroyAllWindows()
            break
    
    except(KeyboardInterrupt):
        print("Turning off camera.")
        webcam.release()
        print("Camera off.")
        print("Program ended.")
        cv2.destroyAllWindows()
        break