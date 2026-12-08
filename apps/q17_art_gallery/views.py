from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import Http404, HttpResponseForbidden
from .models import ArtistProfile, Artwork
from .forms import ArtworkForm

def artwork_list(request):
    artworks = Artwork.objects.filter(is_approved=True).select_related('artist')
    return render(request, 'q17_art_gallery/list.html', {'artworks': artworks})

def artwork_detail(request, pk):
    try:
        artwork = get_object_or_404(Artwork, pk=pk)
    except Http404:
        return render(request, '404.html', {'error_message': f"Artwork #{pk} not found."}, status=404)
    return render(request, 'q17_art_gallery/detail.html', {'artwork': artwork})

@login_required
def submit_artwork(request):
    if request.method == 'POST':
        form = ArtworkForm(request.POST)
        if form.is_valid():
            art = form.save(commit=False)
            art.submitted_by = request.user
            art.save()
            messages.success(request, f"Artwork '{art.title}' submitted for Editor review!")
            return redirect('q17_art_gallery:list')
    else:
        form = ArtworkForm()
    return render(request, 'q17_art_gallery/form.html', {'form': form, 'title': 'Submit Artwork for Review'})

@login_required
def editor_desk(request):
    # Editor group approval
    if not (request.user.groups.filter(name='Editor').exists() or request.user.is_staff):
        return HttpResponseForbidden("Access limited to Editor group.")
    artworks = Artwork.objects.all().select_related('artist', 'submitted_by')
    return render(request, 'q17_art_gallery/editor.html', {'artworks': artworks})

@login_required
def approve_artwork(request, pk):
    if not (request.user.groups.filter(name='Editor').exists() or request.user.is_staff):
        return HttpResponseForbidden("Editor permission required.")
    art = get_object_or_404(Artwork, pk=pk)
    art.is_approved = True
    art.save()
    messages.success(request, f"Artwork '{art.title}' approved for gallery display!")
    return redirect('q17_art_gallery:editor')
