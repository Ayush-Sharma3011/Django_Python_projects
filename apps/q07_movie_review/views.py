from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import Http404, HttpResponseForbidden
from .models import Film, Review
from .forms import ReviewForm

def film_list(request):
    films = Film.objects.all().order_by('-release_year')
    return render(request, 'q07_movie_review/list.html', {'films': films})

def film_detail(request, pk):
    try:
        film = get_object_or_404(Film, pk=pk)
    except Http404:
        return render(request, '404.html', {'error_message': f"Film #{pk} not found in film society catalogue."}, status=404)
    reviews = film.reviews.select_related('user').order_by('-created_at')
    return render(request, 'q07_movie_review/detail.html', {'film': film, 'reviews': reviews})

@login_required
def add_review(request, pk):
    film = get_object_or_404(Film, pk=pk)
    if request.method == 'POST':
        form = ReviewForm(request.POST)
        if form.is_valid():
            rev = form.save(commit=False)
            rev.user = request.user
            rev.film = film
            rev.save()
            messages.success(request, f"Your review for '{film.title}' was posted successfully!")
            return redirect('q07_movie_review:detail', pk=film.pk)
    else:
        form = ReviewForm()
    return render(request, 'q07_movie_review/form.html', {'form': form, 'film': film})

@login_required
def my_reviews(request):
    reviews = Review.objects.filter(user=request.user).select_related('film').order_by('-created_at')
    return render(request, 'q07_movie_review/history.html', {'reviews': reviews})

@login_required
def delete_review(request, pk):
    rev = get_object_or_404(Review, pk=pk)
    # Ownership check
    if rev.user != request.user and not request.user.is_staff:
        return HttpResponseForbidden("You can only delete your own reviews.")
    rev.delete()
    messages.info(request, "Review deleted.")
    return redirect('q07_movie_review:my_reviews')
