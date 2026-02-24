from face_recognition.api import face_encodings, face_locations
from pymongo import MongoClient
import face_recognition
import cv2
import numpy as np
import urllib
from datetime import datetime, date, time, timedelta
from myfirstapp.models import DB_NAME, EMP_COLLECTION, DB_URL, ATTENDANCE_COL, REPORT_COL, DEPT_COL
import requests
import io
from PIL import Image
import time as timer

client = MongoClient(DB_URL)

def getData():
    mydb = client[DB_NAME]
    mycol = mydb[EMP_COLLECTION]
    data = mycol.find({})
    encoding_list = list()
    ids_list = list()
    names_list = list()
    dsgns_list = list()
    depts_list = list()
    salary_list = list()
    medallownces_list = list()
    rentallownces_list = list()
    miscs_list = list()
    totalsalary_list = list()
    for d in data:
        try:
            if d['STATUS']:
                ids_list.append(d['_id'])
                names_list.append(d['Name'])
                dsgns_list.append(d['Designation'])
                depts_list.append(d['Department'])
                encoding_list.append(d['Encoding'])
                salary_list.append(d['Salary'])
                medallownces_list.append(d['MedAllownce'])
                rentallownces_list.append(d['RentAllownce'])
                miscs_list.append(d['Miscellaneous'])
                totalsalary_list.append(d['TotalSalary'])
        except:
            pass
    if len(ids_list)==0 and len(encoding_list)==0:
        return [], []
    return ids_list, names_list, dsgns_list, depts_list, encoding_list, salary_list, medallownces_list, rentallownces_list, miscs_list, totalsalary_list

IDS, NAMES, DESIGNATIONS, DEPARTMENTS, ENCODINGS, SALARIES, MEDALLOWNCES, RENTALLOWNCES, MISCS, TOTALSALARIES = getData()

def getMaxID():
    mydb = client[DB_NAME]
    mycol = mydb[ATTENDANCE_COL]
    data = mycol.find({})
    ids_list = list()
    for d in data:
        try:
            ids_list.append(d['_id'])
        except:
            pass
    if len(ids_list)==0:
        return 0
    return max(ids_list)

def getCurrentDateTime():
        now = datetime.now()
        d_string = now.strftime("%d/%m/%Y")
        t_string = now.strftime("%H:%M:%S")
        return d_string, t_string


def face2Encoding(image):
    face_locations = face_recognition.face_locations(image, model='hog')
    face_encoding = face_recognition.face_encodings(image, known_face_locations=face_locations, model='large')[0]
    return face_encoding

def url2array(url):
    print(url)
    response = requests.get(url)
    image_bytes = io.BytesIO(response.content)
    frame_roi = np.array(Image.open(image_bytes), dtype=np.uint8)
    frame_roi = cv2.cvtColor(frame_roi, cv2.COLOR_BGR2RGB)
    # cv2.imwrite("temp.jpg", frame_roi)
    return frame_roi


def enrollAll():
    global IDS, NAMES, ENCODINGS
    mydb = client[DB_NAME]
    mycol = mydb[EMP_COLLECTION]
    data = mycol.find({})
    for d in data:
        if not d['STATUS']:
            emp_id = d['_id']
            image_url = d['Image']
            image = url2array(image_url)
            face_encoding = face2Encoding(image)
            IDS.append(emp_id) 
            ENCODINGS.append(face_encoding)
            filters = {"_id": emp_id}
            newvalues = { "$set": { 'Encoding': face_encoding.tolist(), "STATUS": True } }
            mycol.update_one(filters, newvalues)
    return "Done"







def matchFace(face):
    global IDS, NAMES, ENCODINGS
    face_encoding = face_recognition.face_encodings(face, known_face_locations=[(0, 196, 196, 0)], model='large')[0]
    try:
        matches = face_recognition.compare_faces(ENCODINGS,face_encoding)

        face_distances = face_recognition.face_distance(ENCODINGS, face_encoding)
        best_match_index = np.argmin(face_distances)
        ID = "Unknown"
        NAME = ""
        if matches[best_match_index]:
            ID = IDS[best_match_index]
            NAME = NAMES[best_match_index]
        return ID, NAME
    except:
        return "Unknown"

def get_db_handle(db_name,host):
    client = MongoClient(host)
    db = client[db_name]

    return db, client

def get_collection_handle(db,collection):
    return db[collection]

def getLog():
    global IDS, NAMES
    mydb = client[DB_NAME]
    mycol = mydb[ATTENDANCE_COL]
    data = mycol.find({})
    ids_list = list()
    types_list = list()
    dates_list = list()
    times_list = list()
    for d in data:
        try:
            ids_list.append(d['hr-id'])
            types_list.append(d['Type'])
            dates_list.append(d['Date'])
            times_list.append(d['Time'])
        except:
            pass

    logdata = list()
    for i in range(len(ids_list)):
        for j in range(len(IDS)):
            if IDS[j] == ids_list[i]:
                if types_list[i] == "IN":
                    logdata.append(NAMES[j] + " has entered at " + dates_list[i] + " " + times_list[i] + "</br>")
                elif types_list[i] == "OUT":
                    logdata.append(NAMES[j] + " has exited at " + dates_list[i] + " " + times_list[i] + "</br>")
    return logdata


def genReport(Date, Date1):
    global IDS, NAMES, DESIGNATIONS, DEPARTMENTS
    date1 = date(int(Date1[0]), int(Date1[1]), int(Date1[2]))
    mydb = client[DB_NAME]
    mycol = mydb[ATTENDANCE_COL]
    myreport = mydb[REPORT_COL]
    data = mycol.find({})
    ids_list = list()
    types_list = list()
    dates_list = list()
    times_list = list()
    for d in data:
        try:
            ids_list.append(d['hr-id'])
            types_list.append(d['Type'])
            dates_list.append(d['Date'])
            times_list.append(d['Time'])
        except:
            pass

    rep_datas = list()
    for j in range(len(IDS)):
        rep_data = dict()
        ins_list = list()
        outs_list = list()
        for i in range(len(ids_list)):
            if IDS[j] == ids_list[i] and Date == dates_list[i]:
                rep_data["hr-id"] = IDS[j]
                rep_data["ID"] = IDS[j]
                rep_data["Name"] = NAMES[j]
                rep_data["Designation"] = DESIGNATIONS[j]
                rep_data["Department"] = DEPARTMENTS[j]
                rep_data["Date"] = dates_list[i]
                if types_list[i] == "IN":
                    ins_list.append(times_list[i])
                elif types_list[i] == "OUT":
                    outs_list.append(times_list[i])
        if ins_list and outs_list and ins_list[-1] < outs_list[-1]:
            rep_data["IN"] = ins_list[0]
            rep_data["OUT"] = outs_list[-1]
            intime = ins_list[0].split(":")
            outtime = outs_list[-1].split(":")
            start = time(int(intime[0]), int(intime[1]), int(intime[2]))
            end = time(int(outtime[0]), int(outtime[1]), int(outtime[2]))
            totaltime = datetime.combine(date1, end) - datetime.combine(date1, start)
            rep_data["TotalTime"] = str(totaltime)
            ins_list1 = list()
            for k in range(len(ins_list)-1):
                in1 = ins_list[k].split(":")
                in2 = ins_list[k+1].split(":")
                in1 = time(int(in1[0]), int(in1[1]), int(in1[2]))
                in2 = time(int(in2[0]), int(in2[1]), int(in2[2]))
                diff = datetime.combine(date1, in2) - datetime.combine(date1, in1)
                if str(diff) > "0:01:00":
                    ins_list1.append(in2)
            outs_list1 = list()
            for k in range(len(outs_list)-1):
                out1 = outs_list[k].split(":")
                out2 = outs_list[k+1].split(":")
                out1 = time(int(out1[0]), int(out1[1]), int(out1[2]))
                out2 = time(int(out2[0]), int(out2[1]), int(out2[2]))
                diff = datetime.combine(date1, out2) - datetime.combine(date1, out1)
                if str(diff) > "0:01:00":
                    outs_list1.append(out1)
            diff = timedelta(hours=0,minutes=0,seconds=0)
            if ins_list1 and outs_list1:
                for k in range(len(ins_list1)):
                    diff = (datetime.combine(date1, ins_list1[k]) - datetime.combine(date1, outs_list1[k])) + diff
            worktime = totaltime - diff
            rep_data["WorkTime"] = str(worktime)

            rep_datas.append(rep_data)
            # myreport.insert_one(rep_data)
    duration_data = {
        "duration_data": rep_datas,
        "IDS": IDS,
        "SALARIES": SALARIES,
        "MEDALLOWNCES": MEDALLOWNCES,
        "RENTALLOWNCES": RENTALLOWNCES,
        "MISCS": MISCS,
        "TOTALSALARIES": TOTALSALARIES
    }
    return duration_data

def getReport():
    mydb = client[DB_NAME]
    myreport = mydb[REPORT_COL]
    data = myreport.find({})
    ids_list = list()
    names_list = list()
    dsgns_list = list()
    depts_list = list()
    dates_list = list()
    ins_list = list()
    outs_list = list()
    totals_list = list()
    works_list = list()
    for d in data:
        try:
            ids_list.append(d['hr-id'])
            names_list.append(d['Name'])
            dsgns_list.append(d['Designation'])
            depts_list.append(d['Department'])
            dates_list.append(d['Date'])
            ins_list.append(d['IN'])
            outs_list.append(d['OUT'])
            totals_list.append(d['TotalTime'])
            works_list.append(d['WorkTime'])
        except:
            pass

    reports = list()
    for i in range(len(ids_list)):
        report = {
            "ID": ids_list[i],
            "Name": names_list[i],
            "Designation": dsgns_list[i],
            "Department": depts_list[i],
            "Date": dates_list[i],
            "IN": ins_list[i],
            "OUT": outs_list[i],
            "TotalTime": totals_list[i],
            "WorkTime": works_list[i]
            }
        reports.append(report)
    
    reportdata = {
		"reportdata": reports
	}
    return reportdata


def getDeptReport():
    global IDS, NAMES, DESIGNATIONS, DEPARTMENTS
    date_string, time_string = getCurrentDateTime()
    mydb = client[DB_NAME]
    depts_col = mydb[DEPT_COL]
    data = depts_col.find({})
    depts = list()
    for d in data:
        try:
            depts.append(d['Name'])
        except:
            pass
    
    mycol = mydb[ATTENDANCE_COL]
    data = mycol.find({})
    ids_list = list()
    types_list = list()
    dates_list = list()
    times_list = list()
    for d in data:
        try:
            ids_list.append(d['hr-id'])
            types_list.append(d['Type'])
            dates_list.append(d['Date'])
            times_list.append(d['Time'])
        except:
            pass

    dept_count = list()
    for i in range(len(depts)):
        dept_count.append(0)
        for j in range(len(IDS)):
            if depts[i] == DEPARTMENTS[j]:
                ins_list = list()
                outs_list = list()
                for k in range(len(ids_list)):
                    if IDS[j] == ids_list[k] and date_string == dates_list[k]:
                        if types_list[k] == "IN":
                            ins_list.append(times_list[k])
                        elif types_list[k] == "OUT":
                            outs_list.append(times_list[k])
                if outs_list and ins_list and outs_list[-1] < ins_list[-1]:
                    dept_count[i] += 1
                elif not outs_list and ins_list:
                    dept_count[i] += 1


    dept_data = {
		"depts": depts,
		"dept_count": dept_count,
		"date": date_string,
		"time": time_string
	}
    return dept_data


def autoOUT():
    date_string, time_string = getCurrentDateTime()

    if time_string == "16:45:00":
        global IDS, NAMES, DESIGNATIONS, DEPARTMENTS
        mydb = client[DB_NAME]
        mycol = mydb[ATTENDANCE_COL]
        myreport = mydb[REPORT_COL]
        data = mycol.find({})
        ids_list = list()
        types_list = list()
        dates_list = list()
        times_list = list()
        for d in data:
            try:
                ids_list.append(d['hr-id'])
                types_list.append(d['Type'])
                dates_list.append(d['Date'])
                times_list.append(d['Time'])
            except:
                pass

        for j in range(len(IDS)):
            out_data = dict()
            ins_list = list()
            outs_list = list()
            for i in range(len(ids_list)):
                if IDS[j] == ids_list[i] and date_string == dates_list[i]:
                    out_data['_id'] = getMaxID()+1
                    out_data["hr-id"] = IDS[j]
                    out_data["Date"] = dates_list[i]
                    out_data["Type"] = "OUT"
                    if types_list[i] == "IN":
                        ins_list.append(times_list[i])
                    elif types_list[i] == "OUT":
                        outs_list.append(times_list[i])
            if outs_list and ins_list and outs_list[-1] < ins_list[-1]:
                out_data["Time"] = time_string
            elif not outs_list and ins_list:
                out_data["Time"] = time_string
            if out_data:
                mycol.insert_one(out_data)
        print("Auto Out Done")
        # Date = date_string.split("/")
        # Date = [Date[2],Date[1],Date[0]]
        # res = genReport(date_string,Date)
        # for rep_data in res["duration_data"]:
        #     myreport.insert_one(rep_data)
        timer.sleep(10)
    return
