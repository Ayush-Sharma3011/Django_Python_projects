from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import Http404, HttpResponseForbidden
from .models import Campaign, Pledge
from .forms import PledgeForm

def campaign_list(request):
    campaigns = Campaign.objects.all().order_by('end_date')
    return render(request, 'q12_charity_tracker/list.html', {'campaigns': campaigns})

def campaign_detail(request, pk):
    try:
        campaign = get_object_or_404(Campaign, pk=pk)
    except Http404:
        return render(request, '404.html', {'error_message': f"Campaign #{pk} not found."}, status=404)
    pledges = campaign.pledges.select_related('user').order_by('-pledge_date')
    return render(request, 'q12_charity_tracker/detail.html', {'campaign': campaign, 'pledges': pledges})

@login_required
def make_pledge(request, pk=None):
    initial = {}
    if pk:
        initial['campaign'] = get_object_or_404(Campaign, pk=pk)
    if request.method == 'POST':
        form = PledgeForm(request.POST)
        if form.is_valid():
            pledge = form.save(commit=False)
            pledge.user = request.user
            pledge.save()
            # Update raised amount
            c = pledge.campaign
            c.raised_amount += pledge.amount
            c.save()
            messages.success(request, f"Thank you! Your pledge of Rs. {pledge.amount} to '{c.title}' was recorded.")
            return redirect('q12_charity_tracker:my_pledges')
    else:
        form = PledgeForm(initial=initial)
    return render(request, 'q12_charity_tracker/form.html', {'form': form, 'title': 'Record Donation Pledge'})

@login_required
def my_pledges(request):
    pledges = Pledge.objects.filter(user=request.user).select_related('campaign').order_by('-pledge_date')
    return render(request, 'q12_charity_tracker/history.html', {'pledges': pledges})
