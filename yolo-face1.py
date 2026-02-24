import cv2
import requests
import numpy as np
import json
import argparse
import signal
import logging
import datetime, time
import os
     
# parse arguments
parser = argparse.ArgumentParser(description='Face Detection using webcam')
parser.add_argument('--src', action='store', default=0, nargs='?', help='Set video source; default is usb webcam')
parser.add_argument('--w', action='store', default=320, nargs='?', help='Set video width')
parser.add_argument('--h', action='store', default=240, nargs='?', help='Set video height')
parser.add_argument('--det', action='store', default='yolo', nargs='?', help='Select detector')
parser.add_argument('--dbl', action='store', default=0, nargs='?', help='Double size')
parser.add_argument('--exp', action='store', default=0.1, nargs='?', help='ExpandBy')
 
args = parser.parse_args()
 
face_api = "http://127.0.0.1:5000/inferImage?returnFaceAttributes=true&returnFaceLandmarks=true&detector=%s&dblScale=%s&expandBy=%f"%(args.det,args.dbl,args.exp)
 
inp_w = int(args.w)
inp_h = int(args.h)
 
# start the camera
cap = cv2.VideoCapture(args.src)
cap.set(cv2.CAP_PROP_FRAME_WIDTH, float(args.w))
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, float(args.h))
ret, frame = cap.read()
 
# catch exit signal
def signal_handler(signal, frame):
    exit(0)
signal.signal(signal.SIGINT, signal_handler)
 
while True:
    _, framex = cap.read()
    key = cv2.waitKey(1) & 0xFF
 
    frame = cv2.resize(framex, (int(args.w),int(args.h)))    
    r, imgbuf = cv2.imencode(".bmp", frame)    
    image = {'pic':bytearray(imgbuf)}    
     
    # perform api request
    r = requests.post(face_api, files=image)    
    result = r.json()
 
    if len(result) > 1:
        faces = result[:-1]
        diag = result[-1]['diagnostics']        
 
        for face in faces:
            rect, gender, age, lmk = [face[i] for i in ['faceRectangle', 'gender', 'age', 'faceLandmarks']]
            x,y,w,h, confidence = [rect[i] for i in ['left', 'top', 'width', 'height', 'confidence']]            
 
            # set threshold on detection confidence
            if confidence < 0.6:
                continue
 
            # sometimes lmk points may be corrupt
            for pt in range(1,69):                             
                lx,ly = lmk[str(pt)]["x"], lmk[str(pt)]["y"]
                if (int(lx) > 4850000000) or (int(lx) < 0):
                    lx = 1
                if (int(ly) > 4850000000) or (int(ly) < 0):
                    ly = 1
                     
                cv2.circle(frame,(lx,ly),1,(255,255,255),-1,8)
                     
            cv2.rectangle(frame,(x,y),(x+w,y+h),(255,0,255),4,8)
            cv2.rectangle(frame, (x,y+h-10), (x+w,y+h), (255,0,255), -1, 8)                       
            cv2.putText(frame, "%0.2f" % (confidence), (x, y+h-2), cv2.FONT_HERSHEY_COMPLEX_SMALL, 0.5, (255, 255, 255),1)            
            cv2.putText(frame, "%s"%(gender[0]), (x+w-10,y+h-2), cv2.FONT_HERSHEY_COMPLEX_SMALL, 0.5,  (255,255,255),1)
 
    cv2.imshow("frame", frame)
    if key == ord('q'):
        break
    if key == ord('s'):
        cv2.imwrite('screen%d.jpg'%count, frame)
 
cap.release()
print("Exit")