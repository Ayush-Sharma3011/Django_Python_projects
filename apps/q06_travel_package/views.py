from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import Http404, HttpResponseForbidden
from .models import Destination, TravelPackage
from .forms import TravelPackageForm

def package_list(request):
    dest_id = request.GET.get('dest')
    packages = TravelPackage.objects.filter(is_active=True).select_related('destination')
    if dest_id:
        packages = packages.filter(destination_id=dest_id)
    destinations = Destination.objects.all()
    return render(request, 'q06_travel_package/list.html', {'packages': packages, 'destinations': destinations})

def package_detail(request, pk):
    try:
        package = get_object_or_404(TravelPackage, pk=pk)
    except Http404:
        return render(request, '404.html', {'error_message': f"Travel package #{pk} does not exist."}, status=404)
    return render(request, 'q06_travel_package/detail.html', {'package': package})

@login_required
def create_package(request):
    # Staff permission check
    if not (request.user.is_staff or request.user.groups.filter(name='Staff').exists()):
        return HttpResponseForbidden("Access Denied: Only staff members can publish travel packages.")
    if request.method == 'POST':
        form = TravelPackageForm(request.POST)
        if form.is_valid():
            pkg = form.save(commit=False)
            pkg.created_by = request.user
            pkg.save()
            messages.success(request, f"Travel package '{pkg.title}' published successfully!")
            return redirect('q06_travel_package:detail', pk=pkg.pk)
    else:
        form = TravelPackageForm()
    return render(request, 'q06_travel_package/form.html', {'form': form, 'title': 'Add New Travel Package'})
