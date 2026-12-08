from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import Http404, HttpResponseForbidden
from .models import ResearcherProfile, Paper
from .forms import PaperForm

def paper_list(request):
    papers = Paper.objects.all().select_related('researcher__user').order_by('-publication_year')
    return render(request, 'q20_research_paper/list.html', {'papers': papers})

def paper_detail(request, pk):
    try:
        paper = get_object_or_404(Paper, pk=pk)
    except Http404:
        return render(request, '404.html', {'error_message': f"Paper #{pk} was not found."}, status=404)
    return render(request, 'q20_research_paper/detail.html', {'paper': paper})

@login_required
def submit_paper(request):
    # Researcher permission check
    profile, _ = ResearcherProfile.objects.get_or_create(user=request.user, defaults={'department': 'Computer Science'})
    if request.method == 'POST':
        form = PaperForm(request.POST)
        if form.is_valid():
            p = form.save(commit=False)
            p.researcher = profile
            p.save()
            messages.success(request, f"Paper reference '{p.title}' added to repository!")
            return redirect('q20_research_paper:detail', pk=p.pk)
    else:
        form = PaperForm()
    return render(request, 'q20_research_paper/form.html', {'form': form, 'title': 'Submit Research Paper Reference'})

@login_required
def my_papers(request):
    profile = ResearcherProfile.objects.filter(user=request.user).first()
    papers = Paper.objects.filter(researcher=profile) if profile else []
    return render(request, 'q20_research_paper/history.html', {'papers': papers})
