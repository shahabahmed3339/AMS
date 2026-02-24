import cv2
from time import sleep, time
from imutils import paths
import face_recognition
from pymongo import MongoClient
from datetime import datetime
from imutils.video import VideoStream
import os
from django.conf import settings
import pickle
from myfirstapp.utils import matchFace, client, getCurrentDateTime, getMaxID
from myfirstapp.models import *
import numpy as np
import winsound

mydb = client[DB_NAME]
mycol = mydb[ATTENDANCE_COL]
# Create the haar cascade
# faceCascade = cv2.CascadeClassifier(cascPath)
faceCascade = cv2.CascadeClassifier(os.path.join(
			settings.BASE_DIR,'opencv_haarcascade_data/haarcascade_frontalface_default.xml'))
framePath = os.path.join(settings.BASE_DIR,'Images/Frames/')
facePath = os.path.join(settings.BASE_DIR,'Images/Faces/')
imgPath1 = os.path.join(settings.BASE_DIR,'face_enc')

data = pickle.loads(open(imgPath1, "rb").read())
camera_type = "IN"
frame_skip = 2


modelpath = os.path.join(settings.BASE_DIR,'models/')
modelFile = modelpath+"res10_300x300_ssd_iter_140000.caffemodel"
configFile = modelpath+"deploy.prototxt.txt"
net = cv2.dnn.readNetFromCaffe(configFile, modelFile)


class VideoCamera(object):
	def __init__(self):
		self.video = VideoStream(0).start()
		self.img_id = 0
		self.face_id = 0
		self.frame_count = 1

	def __del__(self):
		self.video.stop()

	def get_frame(self):
		image = self.video.read()
		# We are using Motion JPEG, but OpenCV defaults to capture raw images,
		# so we must encode it into JPEG in order to correctly display the
		# video stream.
		date_string, time_string = getCurrentDateTime()
		h, w = image.shape[:2]
		blob = cv2.dnn.blobFromImage(cv2.resize(image, (300, 300)), 1.0,
		(300, 300), (104.0, 117.0, 123.0))
		net.setInput(blob)
		faces = net.forward()
		#to draw faces on image
		for i in range(faces.shape[2]):
				confidence = faces[0, 0, i, 2]
				if confidence > 0.5:
					box = faces[0, 0, i, 3:7] * np.array([w, h, w, h])
					(x, y, x1, y1) = box.astype("int")
					# cv2.rectangle(image, (x, y), (x1, y1), (0, 0, 255), 2)
					face_image = image[y:y1,x:x1]
					face_id, face_name = matchFace(face_image)
					if face_name:
						frequency = 2500  # Set Frequency To 2500 Hertz
						duration = 500  # Set Duration To 1000 ms == 1 second
						winsound.Beep(frequency, duration)
					mydata = dict()
					if not face_id == "Unknown":
						mydata['hr-id'] = face_id
					mydata['_id'] = getMaxID()+1
					mydata['Date'] = date_string
					mydata['Type'] = camera_type
					mydata['Time'] = time_string
					face_path = "Images/Faces/" + date_string.replace("/","_") + "_" + time_string.replace(":", "_") + ".jpg"
					mydata['Face_URL'] = "http://127.0.0.1:6969/" + face_path.split("/")[-1]
					if self.frame_count%frame_skip==0:
						mycol.insert_one(mydata)
					cv2.rectangle(image, (x, y), (x1, y1), (0, 255, 0), 2)
					cv2.putText(image, str(face_id)+' '+face_name, (x, y), cv2.FONT_HERSHEY_SIMPLEX,
						0.75, (0, 255, 0), 2)
			# imgname = str(self.img_id)+'.jpg'
			# cv2.imwrite(face_path, face_image)


		# frame_flip = cv2.flip(image,1)
		self.frame_count += 1
		ret, jpeg = cv2.imencode('.jpg', image)
		return jpeg.tobytes()

	def detect_face(self):
		image = self.video.read()
		date_string, time_string = getCurrentDateTime()
		h, w = image.shape[:2]
		blob = cv2.dnn.blobFromImage(cv2.resize(image, (300, 300)), 1.0,
		(300, 300), (104.0, 117.0, 123.0))
		net.setInput(blob)
		faces = net.forward()
		#to draw faces on image
		for i in range(faces.shape[2]):
				confidence = faces[0, 0, i, 2]
				if confidence > 0.5:
					box = faces[0, 0, i, 3:7] * np.array([w, h, w, h])
					(x, y, x1, y1) = box.astype("int")
					cv2.rectangle(image, (x, y), (x1, y1), (0, 0, 255), 2)
					face = image[y:y1,x:x1]
					self.face_id = self.face_id+1
					facename = date_string.replace("/","_") + "_" + time_string.replace(":", "_") + " face"+str(self.face_id)+".jpg"
					cv2.imwrite(facePath+facename,face)

		
		self.img_id = self.img_id+1
		imgname = date_string.replace("/","_") + "_" + time_string.replace(":", "_") + " img"+str(self.img_id)+".jpg"
		cv2.imwrite(framePath+imgname,image)
		ret, jpeg = cv2.imencode('.jpg', image)
		return jpeg.tobytes()

	# def ams(self):
	# 	frame = self.video.read()

	# 	frame = cv2.flip(frame,1)
	# 	gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
	# 	faces = faceCascade.detectMultiScale(gray,
    #                                         scaleFactor=1.1,
    #                                         minNeighbors=5,
    #                                         minSize=(60, 60),
    #                                         flags=cv2.CASCADE_SCALE_IMAGE)
	# 	rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
	# 	encodings = face_recognition.face_encodings(rgb,num_jitters=1)
	# 	names = []
	# 	for encoding in encodings:
	# 		matches = face_recognition.compare_faces(data["encodings"],
    #         encoding)
	# 		name = "Unknown"
	# 		if True in matches:
	# 			matchedIdxs = [i for (i, b) in enumerate(matches) if b]
	# 			counts = {}
	# 			for i in matchedIdxs:
	# 				name = data["names"][i]
	# 				counts[name] = counts.get(name, 0) + 1
	# 				name = max(counts, key=counts.get)
	# 			names.append(name)
	# 		for ((x, y, w, h), name) in zip(faces, names):
	# 			cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
	# 			cv2.putText(frame, name, (x, y), cv2.FONT_HERSHEY_SIMPLEX,
	# 			0.75, (0, 255, 0), 2)
	# 	ret, jpeg = cv2.imencode('.jpg', frame)
	# 	return jpeg.tobytes()