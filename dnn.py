import cv2
import numpy as np

camera = cv2.VideoCapture(0)

modelFile = "models/res10_300x300_ssd_iter_140000.caffemodel"
configFile = "models/deploy.prototxt.txt"
net = cv2.dnn.readNetFromCaffe(configFile, modelFile)
count = 0
# https://www.geeksforgeeks.org/python-opencv-capture-video-from-camera/?ref=lbp?
while True:
    res, img = camera.read()
    h, w = img.shape[:2]
    blob = cv2.dnn.blobFromImage(cv2.resize(img, (300, 300)), 1.0,
    (300, 300), (104.0, 117.0, 123.0))
    net.setInput(blob)
    faces = net.forward()
    #to draw faces on image
    for i in range(faces.shape[2]):
            confidence = faces[0, 0, i, 2]
            if confidence > 0.5:
                box = faces[0, 0, i, 3:7] * np.array([w, h, w, h])
                (x, y, x1, y1) = box.astype("int")
                cv2.rectangle(img, (x, y), (x1, y1), (0, 0, 255), 2)

    count = count+1
    imgname = "img"+str(count)+".jpg"
    cv2.imwrite("Faces/"+imgname,img)
    cv2.imshow('display', img)
    if cv2.waitKey(1) == 27:
        break

camera.release()
cv2.destroyAllWindows()