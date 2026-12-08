from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import Http404, HttpResponseForbidden
from .models import MenuItem, Feedback
from .forms import FeedbackForm

def menu_list(request):
    cat = request.GET.get('category')
    items = MenuItem.objects.all().order_by('category', 'name')
    if cat:
        items = items.filter(category=cat)
    categories = [c[0] for c in MenuItem.CATEGORY_CHOICES]
    return render(request, 'q02_cafeteria/list.html', {
        'items': items,
        'categories': categories,
        'selected_cat': cat,
    })

def item_detail(request, pk):
    try:
        item = get_object_or_404(MenuItem, pk=pk)
    except Http404:
        return render(request, '404.html', {
            'error_message': f"Menu Item with ID #{pk} was not found on today's cafeteria menu."
        }, status=404)
    feedbacks = item.feedbacks.select_related('user').order_by('-created_at')
    return render(request, 'q02_cafeteria/detail.html', {'item': item, 'feedbacks': feedbacks})

@login_required
def submit_feedback(request, item_pk=None):
    initial_data = {}
    if item_pk:
        item = get_object_or_404(MenuItem, pk=item_pk)
        initial_data['menu_item'] = item

    if request.method == 'POST':
        form = FeedbackForm(request.POST)
        if form.is_valid():
            fb = form.save(commit=False)
            fb.user = request.user
            fb.save()
            messages.success(request, f"Thank you! Your feedback for '{fb.menu_item.name}' was posted.")
            return redirect('q02_cafeteria:my_feedback')
        else:
            messages.error(request, "Please correct the errors in your feedback submission.")
    else:
        form = FeedbackForm(initial=initial_data)
    return render(request, 'q02_cafeteria/form.html', {'form': form, 'title': 'Submit Cafeteria Feedback'})

@login_required
def my_feedback(request):
    feedbacks = Feedback.objects.filter(user=request.user).select_related('menu_item').order_by('-created_at')
    return render(request, 'q02_cafeteria/history.html', {'feedbacks': feedbacks})

@login_required
def delete_feedback(request, pk):
    fb = get_object_or_404(Feedback, pk=pk)
    # Ownership check
    if fb.user != request.user and not request.user.is_staff:
        return HttpResponseForbidden("You can only delete your own feedback!")
    fb.delete()
    messages.info(request, "Feedback entry deleted successfully.")
    return redirect('q02_cafeteria:my_feedback')
