from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import Http404, HttpResponseForbidden
from .models import NoticeCategory, Notice
from .forms import NoticeForm

def notice_list(request):
    notices = Notice.objects.all().select_related('category', 'posted_by').order_by('-is_urgent', '-date_posted')
    return render(request, 'q15_digital_noticeboard/list.html', {'notices': notices})

def notice_detail(request, pk):
    try:
        notice = get_object_or_404(Notice, pk=pk)
    except Http404:
        return render(request, '404.html', {'error_message': f"Notice #{pk} was not found."}, status=404)
    return render(request, 'q15_digital_noticeboard/detail.html', {'notice': notice})

@login_required
def publish_notice(request):
    # Staff group permission check
    if not (request.user.is_staff or request.user.groups.filter(name='Staff').exists()):
        return HttpResponseForbidden("Access Denied: Only staff members can publish school notices.")
    if request.method == 'POST':
        form = NoticeForm(request.POST)
        if form.is_valid():
            n = form.save(commit=False)
            n.posted_by = request.user
            n.save()
            messages.success(request, f"Notice '{n.title}' published on noticeboard!")
            return redirect('q15_digital_noticeboard:list')
    else:
        form = NoticeForm()
    return render(request, 'q15_digital_noticeboard/form.html', {'form': form, 'title': 'Publish School Notice'})
