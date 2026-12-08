from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def hello(request):
    return HttpResponse("Hello Django")

# def student(request, roll_no):

#     marks = 75
#     result = "Pass"

#     context = {
#         'roll_no': roll_no,
#         'marks': marks,
#         'result': result
#     }

#     return render(request, 'result.html', context)
def student(request, roll_no):

    if request.method == "GET":

        return render(request, 'student.html')

    elif request.method == "POST":

        marks = request.POST.get('marks')

        if int(marks) >= 40:
            result = "Pass"
        else:
            result = "Fail"

        return render(
            request,
            'student.html',
            {
                'marks': marks,
                'result': result
            }
        )

def date_view(request, day, month , year):
    return HttpResponse(f"Date: {day}/{month}/{year}")