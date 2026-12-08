from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import Http404, HttpResponse
from .models import FoundItem, LostReport
from .forms import LostReportForm

def item_list(request):
    # Session or cookie preference
    cat_pref = request.session.get('q1_category', request.COOKIES.get('q1_cat_cookie', ''))
    selected_cat = request.GET.get('category', cat_pref)

    items = FoundItem.objects.all().order_by('-date_found')
    if selected_cat and selected_cat != 'All':
        items = items.filter(category=selected_cat)
        request.session['q1_category'] = selected_cat

    categories = [c[0] for c in FoundItem.CATEGORY_CHOICES]
    response = render(request, 'q01_lost_found/list.html', {
        'items': items,
        'categories': categories,
        'selected_cat': selected_cat,
    })
    if selected_cat:
        response.set_cookie('q1_cat_cookie', selected_cat, max_age=3600*24)
    return response

def item_detail(request, pk):
    try:
        item = get_object_or_404(FoundItem, pk=pk)
    except Http404:
        return render(request, '404.html', {
            'error_message': f"Found Item with ID #{pk} does not exist in our lost-and-found records."
        }, status=404)
    return render(request, 'q01_lost_found/detail.html', {'item': item})

@login_required
def report_lost(request):
    if request.method == 'POST':
        form = LostReportForm(request.POST)
        if form.is_valid():
            report = form.save(commit=False)
            report.user = request.user
            report.save()
            messages.success(request, f"Lost report for '{report.item_name}' registered successfully!")
            # POST-Redirect-GET pattern
            return redirect('q01_lost_found:my_reports')
        else:
            messages.error(request, "Please correct the form errors.")
    else:
        form = LostReportForm()
    return render(request, 'q01_lost_found/form.html', {'form': form, 'title': 'Report a Lost Item'})

@login_required
def my_reports(request):
    reports = LostReport.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'q01_lost_found/history.html', {'reports': reports})

def set_preference(request):
    cat = request.GET.get('cat', 'All')
    request.session['q1_category'] = cat
    messages.info(request, f"Preference saved: Default category set to '{cat}'.")
    response = redirect('q01_lost_found:list')
    response.set_cookie('q1_cat_cookie', cat, max_age=86400)
    return response
