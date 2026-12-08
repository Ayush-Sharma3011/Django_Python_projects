from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import Http404, HttpResponseForbidden
from .models import Quiz, QuizAttempt
from .forms import QuizAttemptForm

def quiz_list(request):
    quizzes = Quiz.objects.all().order_by('subject')
    return render(request, 'q27_quiz_attempt/list.html', {'quizzes': quizzes})

def quiz_detail(request, pk):
    try:
        quiz = get_object_or_404(Quiz, pk=pk)
    except Http404:
        return render(request, '404.html', {'error_message': f"Quiz #{pk} not found."}, status=404)
    return render(request, 'q27_quiz_attempt/detail.html', {'quiz': quiz})

@login_required
def take_quiz(request, pk=None):
    initial = {}
    if pk:
        initial['quiz'] = get_object_or_404(Quiz, pk=pk)
    if request.method == 'POST':
        form = QuizAttemptForm(request.POST)
        if form.is_valid():
            att = form.save(commit=False)
            att.user = request.user
            att.passed = (att.score >= att.quiz.passing_score)
            att.save()
            messages.success(request, f"Attempt recorded! Score: {att.score}/{att.quiz.total_questions}")
            return redirect('q27_quiz_attempt:my_attempts')
    else:
        form = QuizAttemptForm(initial=initial)
    return render(request, 'q27_quiz_attempt/form.html', {'form': form, 'title': 'Take Assessment Quiz'})

@login_required
def my_attempts(request):
    # Learners see only their own attempts
    attempts = QuizAttempt.objects.filter(user=request.user).select_related('quiz').order_by('-attempted_at')
    return render(request, 'q27_quiz_attempt/history.html', {'attempts': attempts})

@login_required
def instructor_review(request):
    # Instructors can review all attempts
    if not (request.user.groups.filter(name='Instructor').exists() or request.user.is_staff):
        return HttpResponseForbidden("Instructor group permission required.")
    all_attempts = QuizAttempt.objects.all().select_related('user', 'quiz').order_by('-attempted_at')
    return render(request, 'q27_quiz_attempt/instructor.html', {'attempts': all_attempts})
