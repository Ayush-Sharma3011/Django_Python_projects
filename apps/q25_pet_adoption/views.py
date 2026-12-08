from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import Http404, HttpResponseForbidden
from .models import Animal, AdoptionEnquiry
from .forms import AdoptionEnquiryForm

def animal_list(request):
    animals = Animal.objects.filter(is_adopted=False).order_by('name')
    return render(request, 'q25_pet_adoption/list.html', {'animals': animals})

def animal_detail(request, pk):
    try:
        animal = get_object_or_404(Animal, pk=pk)
    except Http404:
        return render(request, '404.html', {'error_message': f"Animal #{pk} was not found."}, status=404)
    return render(request, 'q25_pet_adoption/detail.html', {'animal': animal})

@login_required
def submit_enquiry(request, pk=None):
    initial = {}
    if pk:
        initial['animal'] = get_object_or_404(Animal, pk=pk)
    if request.method == 'POST':
        form = AdoptionEnquiryForm(request.POST)
        if form.is_valid():
            e = form.save(commit=False)
            e.user = request.user
            e.save()
            messages.success(request, f"Adoption application for {e.animal.name} submitted!")
            return redirect('q25_pet_adoption:my_enquiries')
    else:
        form = AdoptionEnquiryForm(initial=initial)
    return render(request, 'q25_pet_adoption/form.html', {'form': form, 'title': 'Submit Pet Adoption Enquiry'})

@login_required
def my_enquiries(request):
    enquiries = AdoptionEnquiry.objects.filter(user=request.user).select_related('animal')
    return render(request, 'q25_pet_adoption/history.html', {'enquiries': enquiries})

@login_required
def staff_animal_desk(request):
    if not (request.user.is_staff or request.user.groups.filter(name='Staff').exists()):
        return HttpResponseForbidden("Shelter staff permission required.")
    all_animals = Animal.objects.all().order_by('is_adopted', 'name')
    return render(request, 'q25_pet_adoption/staff.html', {'animals': all_animals})

@login_required
def toggle_adopted(request, pk):
    if not (request.user.is_staff or request.user.groups.filter(name='Staff').exists()):
        return HttpResponseForbidden("Staff only.")
    a = get_object_or_404(Animal, pk=pk)
    a.is_adopted = not a.is_adopted
    a.save()
    messages.info(request, f"Status for {a.name} updated.")
    return redirect('q25_pet_adoption:staff')
