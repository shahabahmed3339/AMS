from django.shortcuts import render
from utils import get_db_handle, get_collection_handle
from django.http import HttpResponse
from django.http.response import JsonResponse, StreamingHttpResponse
from myfirstapp.camera import VideoCamera
from myfirstapp.utils import enrollAll, getLog, genReport, getReport, getDeptReport, autoOUT
from django.contrib import messages
from datetime import datetime, date, time, timedelta
from django.views.decorators.csrf import csrf_exempt

def index(request):
	return render(request, "home.html")

def ams(request):
	return render(request, "ams.html")


def gen(camera):
	while True:
		frame = camera.get_frame()

		# messages.success(request, "Message sent." )
		yield (b'--frame\r\n'
					b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n\r\n')


def video_feed(request):
	return StreamingHttpResponse(gen(VideoCamera()),
					content_type='multipart/x-mixed-replace; boundary=frame')


def detect(camera):
	while True:
		frame = camera.detect_face()

		yield (b'--frame\r\n'
				b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n\r\n')


def face_detection(request):
	return StreamingHttpResponse(detect(VideoCamera()),
					content_type='multipart/x-mixed-replace; boundary=frame')

# def attendance(request):
#     return render(request,'attendance.html')

def enroll(request):
	res =  enrollAll()
	return HttpResponse(res)

def log_data(request):
	res = getLog()
	logdata = {
		"logdata": res
	}
	return JsonResponse(logdata)

def gen_report(request):
	res =  genReport()
	return HttpResponse(res)

def get_report(request):
	res =  getReport()
	return render(request, "attendance_report.html", res)

def get_dept_report(request):
	res =  getDeptReport()
	return JsonResponse(res)

def auto_out(request):
	while True:
		autoOUT()

def gen_report_form(request):
	return render(request, "gen_report.html")

def get_duration_report(StartDate, EndDate):
		report = list()
		while StartDate <= EndDate:
			StartDate1 = StartDate.split("-")
			StartDate = StartDate1[2]+"/"+StartDate1[1]+"/"+StartDate1[0]
			res = genReport(StartDate, StartDate1)
			report.append(res)
			a_date = date(int(StartDate1[0]), int(StartDate1[1]), int(StartDate1[2]))
			days = timedelta(1)
			new_date = a_date + days
			StartDate = str(new_date)
		IDS = report[0]["IDS"]
		working_days = list()
		working_hours = list()
		for i in range(len(IDS)):
			working_days.append(0)
			for j in range(len(report)):
				for k in range(len(report[j]["duration_data"])):
					if IDS[i] == report[j]["duration_data"][k]["ID"]:
						working_days[i] += 1
		for i in range(len(IDS)):
			working_hours.append(timedelta(hours=0,minutes=0,seconds=0))
			for j in range(len(report)):
				for k in range(len(report[j]["duration_data"])):
					if IDS[i] == report[j]["duration_data"][k]["ID"]:
						worktime = report[j]["duration_data"][k]["WorkTime"]
						worktime = worktime.split(":")
						worktime = timedelta(hours=int(worktime[0]), minutes=int(worktime[1]), seconds=int(worktime[2]))
						working_hours[i] += worktime
		for i in range(len(working_hours)):
			secs = working_hours[i].seconds
			working_hours[i] = round(secs/3600, 2)
		reportdata = {
			"reportdata": report,
			"IDS": IDS,
			"workingdays": working_days,
			"workinghours": working_hours
		}
		return reportdata


@csrf_exempt
def duration_report(request):
	if request.method == "POST":
		StartDate = request.POST['StartDate']
		EndDate = request.POST['EndDate']
		reportdata = get_duration_report(StartDate, EndDate)
		return render(request, "duration_report.html", reportdata)
		# return HttpResponse(res)
	return render(request, "duration_report.html")

@csrf_exempt
def duration_report1(request):
	if request.method == "POST":
		StartDate = request.POST['StartDate']
		EndDate = request.POST['EndDate']
		reportdata = get_duration_report(StartDate, EndDate)
		return JsonResponse(reportdata)
	return HttpResponse("Hello")

@csrf_exempt
def duration_report2(request):
	if request.method == "POST":
		Month = request.POST['Month']
		Month1 = Month.split("-")
		y = int(Month1[0])
		m = int(Month1[1])
		ndays = 31
		if not m == 12:
			ndays = (date(y, m+1, 1) - date(y, m, 1)).days
		StartDate = str(date(y, m, 1))
		EndDate = str(date(y, m, ndays))
		reportdata = get_duration_report(StartDate, EndDate)
		return JsonResponse(reportdata)
	return HttpResponse("Hello")
		
@csrf_exempt
def payroll_calculator(request):
	if request.method == "POST":
		Slabs  = [0,600000,1200000,1800000,2500000,3500000,5000000,8000000,12000000,30000000,50000000,75000000]
		Inc = [0,0,30000,90000,195000,370000,670000,1345000,2345000,7295000,13295000,21420000]
		Rate = [0,5,10,15,17.5,20,22.5,25,27.5,30,32.5,35]
		# prvFund = 0
		Salary = int(request.POST['Salary'])
		prvFund = int(request.POST['prvFund'])
		Fund = Salary * (prvFund/100)
		YearlySalary = Salary * 12
		YearlyTax = 0
		for i in range(1,len(Slabs)-1):
			if YearlySalary > Slabs[i] and YearlySalary <= Slabs[i+1]:
				YearlyTax = round(((YearlySalary - Slabs[i]) * Rate[i]/100) + Inc[i])
				break
			elif YearlySalary > Slabs[i+1]:
				YearlyTax = round(((YearlySalary - Slabs[i+1]) * Rate[i+1]/100) + Inc[i+1])
		Tax = YearlyTax / 12
		NetSalary = (Salary - Tax) - Fund
		YearlyNet = NetSalary * 12
		Result = {
			"Salary": Salary,
			"Tax": Tax,
			"prvFund": Fund,
			"NetSalary": NetSalary,
			"YearlySalary": YearlySalary,
			"YearlyTax": YearlyTax,
			"YearlyNet": YearlyNet,
		}
		return JsonResponse(Result)
	return HttpResponse("Hello")




# def days_cur_month(m, y):
# 	ndays = (date(y, m+1, 1) - date(y, m, 1)).days
# 	d1 = date(y, m, 1)
# 	d2 = date(y, m, ndays)
# 	delta = d2 - d1
# 	print(ndays)
# 	print(d1)
# 	print(d2)
# 	print(delta)
	
# 	return [(d1 + timedelta(days=i)).strftime('%Y-%m-%d') for i in range(delta.days + 1)]

# def recognize(camera):
# 	while True:
# 		frame = camera.ams()
# 		yield (b'--frame\r\n'
# 				b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n\r\n')


# def recognition(request):
# 	return StreamingHttpResponse(recognize(VideoCamera()),
# 					content_type='multipart/x-mixed-replace; boundary=frame')

# Create your views here.

