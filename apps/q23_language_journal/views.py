from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import Http404, HttpResponseForbidden
from .models import VocabularyEntry
from .forms import VocabularyEntryForm

@login_required
def journal_list(request):
    # Cookie / Session preference for learning level
    cookie_level = request.COOKIES.get('q23_level', '')
    selected_level = request.GET.get('level', cookie_level)

    entries = VocabularyEntry.objects.filter(user=request.user).order_by('-date_added')
    if selected_level and selected_level != 'All':
        entries = entries.filter(level=selected_level)

    response = render(request, 'q23_language_journal/list.html', {
        'entries': entries,
        'selected_level': selected_level,
    })
    if selected_level:
        response.set_cookie('q23_level', selected_level, max_age=86400)
    return response

@login_required
def journal_detail(request, pk):
    try:
        entry = get_object_or_404(VocabularyEntry, pk=pk)
    except Http404:
        return render(request, '404.html', {'error_message': f"Vocabulary entry #{pk} was not found."}, status=404)
    if entry.user != request.user and not request.user.is_staff:
        return HttpResponseForbidden("Access Denied: You cannot view others' private journals.")
    return render(request, 'q23_language_journal/detail.html', {'entry': entry})

@login_required
def add_entry(request):
    if request.method == 'POST':
        form = VocabularyEntryForm(request.POST)
        if form.is_valid():
            e = form.save(commit=False)
            e.user = request.user
            e.save()
            messages.success(request, f"Word '{e.word}' added to your vocabulary journal!")
            return redirect('q23_language_journal:list')
    else:
        form = VocabularyEntryForm()
    return render(request, 'q23_language_journal/form.html', {'form': form, 'title': 'Add New Vocabulary Word'})
