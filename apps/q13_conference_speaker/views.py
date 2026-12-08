from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import Http404, HttpResponseForbidden
from .models import Speaker, SessionProposal
from .forms import ProposalForm

def speaker_list(request):
    speakers = Speaker.objects.all().order_by('name')
    return render(request, 'q13_conference_speaker/list.html', {'speakers': speakers})

def speaker_detail(request, pk):
    try:
        speaker = get_object_or_404(Speaker, pk=pk)
    except Http404:
        return render(request, '404.html', {'error_message': f"Speaker #{pk} was not found."}, status=404)
    return render(request, 'q13_conference_speaker/detail.html', {'speaker': speaker})

@login_required
def submit_proposal(request):
    if request.method == 'POST':
        form = ProposalForm(request.POST)
        if form.is_valid():
            prop = form.save(commit=False)
            prop.submitter = request.user
            prop.save()
            messages.success(request, f"Session proposal '{prop.title}' submitted!")
            return redirect('q13_conference_speaker:my_proposals')
    else:
        form = ProposalForm()
    return render(request, 'q13_conference_speaker/form.html', {'form': form, 'title': 'Submit Conference Proposal'})

@login_required
def my_proposals(request):
    proposals = SessionProposal.objects.filter(submitter=request.user).order_by('-submitted_at')
    return render(request, 'q13_conference_speaker/history.html', {'proposals': proposals})

@login_required
def organiser_desk(request):
    if not (request.user.groups.filter(name='Organiser').exists() or request.user.is_staff):
        return HttpResponseForbidden("Access limited to Conference Organiser group.")
    all_proposals = SessionProposal.objects.all().select_related('submitter', 'speaker').order_by('-submitted_at')
    return render(request, 'q13_conference_speaker/organiser.html', {'proposals': all_proposals})
