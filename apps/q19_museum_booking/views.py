from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import Http404
from .models import Exhibition, VisitBooking
from .forms import VisitBookingForm

def exhibition_list(request):
    exhibitions = Exhibition.objects.all().order_by('start_date')
    temp_conf = request.session.get('temp_museum_booking')
    return render(request, 'q19_museum_booking/list.html', {'exhibitions': exhibitions, 'temp_conf': temp_conf})

def exhibition_detail(request, pk):
    try:
        exhibition = get_object_or_404(Exhibition, pk=pk)
    except Http404:
        return render(request, '404.html', {'error_message': f"Exhibition #{pk} was not found."}, status=404)
    return render(request, 'q19_museum_booking/detail.html', {'exhibition': exhibition})

@login_required
def book_visit(request, pk=None):
    initial = {}
    if pk:
        initial['exhibition'] = get_object_or_404(Exhibition, pk=pk)
    if request.method == 'POST':
        form = VisitBookingForm(request.POST)
        if form.is_valid():
            b = form.save(commit=False)
            b.user = request.user
            b.total_amount = b.tickets_count * b.exhibition.ticket_price
            b.save()
            # Session to store temporary booking confirmation
            request.session['temp_museum_booking'] = {
                'token': b.confirmation_token,
                'exhibition': b.exhibition.title,
                'tickets': b.tickets_count,
                'amount': float(b.total_amount),
            }
            messages.success(request, f"Museum visit booked! Token: {b.confirmation_token}")
            return redirect('q19_museum_booking:my_bookings')
    else:
        form = VisitBookingForm(initial=initial)
    return render(request, 'q19_museum_booking/form.html', {'form': form, 'title': 'Book Museum Visit'})

@login_required
def my_bookings(request):
    bookings = VisitBooking.objects.filter(user=request.user).select_related('exhibition').order_by('-booked_at')
    temp_conf = request.session.get('temp_museum_booking')
    return render(request, 'q19_museum_booking/history.html', {'bookings': bookings, 'temp_conf': temp_conf})
