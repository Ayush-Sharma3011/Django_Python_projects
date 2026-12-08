from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import Http404, HttpResponseForbidden
from .models import Course, CourseEnquiry
from .forms import CourseEnquiryForm

def course_list(request):
    courses = Course.objects.all().order_by('code')
    pref_code = request.COOKIES.get('q9_pref_course', '')
    return render(request, 'q09_course_enquiry/list.html', {'courses': courses, 'pref_code': pref_code})

def course_detail(request, pk):
    try:
        course = get_object_or_404(Course, pk=pk)
    except Http404:
        return render(request, '404.html', {'error_message': f"Course #{pk} is not offered currently."}, status=404)
    response = render(request, 'q09_course_enquiry/detail.html', {'course': course})
    # Remember user preference via cookie
    response.set_cookie('q9_pref_course', course.code, max_age=86400)
    return response

def submit_enquiry(request, pk=None):
    initial = {}
    if pk:
        initial['course'] = get_object_or_404(Course, pk=pk)
    if request.method == 'POST':
        form = CourseEnquiryForm(request.POST)
        if form.is_valid():
            enq = form.save()
            messages.success(request, f"Thank you {enq.name}! Your enquiry for {enq.course.title} has been logged.")
            return redirect('q09_course_enquiry:list')
    else:
        form = CourseEnquiryForm(initial=initial)
    return render(request, 'q09_course_enquiry/form.html', {'form': form, 'title': 'Send Course Enquiry'})

@login_required
def staff_enquiry_list(request):
    # Protected staff enquiry view
    if not (request.user.is_staff or request.user.groups.filter(name='Staff').exists()):
        return HttpResponseForbidden("Forbidden: Staff group permission required.")
    enquiries = CourseEnquiry.objects.all().select_related('course').order_by('-submitted_at')
    return render(request, 'q09_course_enquiry/staff.html', {'enquiries': enquiries})
