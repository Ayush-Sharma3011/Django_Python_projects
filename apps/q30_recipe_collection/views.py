from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import Http404
from .models import RecipeCategory, Recipe
from .forms import RecipeForm

def recipe_list(request):
    session_cat = request.session.get('q30_recipe_cat')
    cat_id = request.GET.get('cat', session_cat)

    recipes = Recipe.objects.all().select_related('category', 'author').order_by('-created_at')
    if cat_id:
        recipes = recipes.filter(category_id=cat_id)
        request.session['q30_recipe_cat'] = cat_id

    categories = RecipeCategory.objects.all()
    return render(request, 'q30_recipe_collection/list.html', {
        'recipes': recipes,
        'categories': categories,
        'selected_cat': str(cat_id) if cat_id else '',
    })

def recipe_detail(request, pk):
    try:
        recipe = get_object_or_404(Recipe, pk=pk)
    except Http404:
        return render(request, '404.html', {'error_message': f"Recipe #{pk} was not found."}, status=404)
    return render(request, 'q30_recipe_collection/detail.html', {'recipe': recipe})

@login_required
def submit_recipe(request):
    if request.method == 'POST':
        form = RecipeForm(request.POST)
        if form.is_valid():
            r = form.save(commit=False)
            r.author = request.user
            r.save()
            messages.success(request, f"Recipe '{r.title}' published successfully!")
            return redirect('q30_recipe_collection:detail', pk=r.pk)
    else:
        form = RecipeForm()
    return render(request, 'q30_recipe_collection/form.html', {'form': form, 'title': 'Publish New Recipe'})

@login_required
def my_recipes(request):
    recipes = Recipe.objects.filter(author=request.user).order_by('-created_at')
    return render(request, 'q30_recipe_collection/history.html', {'recipes': recipes})
