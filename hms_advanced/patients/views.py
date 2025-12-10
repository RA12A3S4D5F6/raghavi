# patients/views.py
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.decorators import user_passes_test
from django.db.models import Q
from django.shortcuts import render
from .models import Patient
from .forms import PatientForm
# A helper function to test user roles
def is_doctor_or_staff(user):
    return user.is_authenticated and (user.role == 'doctor' or user.role == 'staff')

@user_passes_test(is_doctor_or_staff, login_url='/accounts/login/')
def patient_list(request):
    """
    View to display a list of all patients.
    Accessible only to users with the 'doctor' or 'staff' role.
    Now includes search functionality.
    """
    patients = Patient.objects.all().order_by('last_name')
    query = request.GET.get('q')

    if query:
        patients = patients.filter(
            Q(first_name__icontains=query) |
            Q(last_name__icontains=query) |
            Q(contact_info__icontains=query) |
            Q(medical_history__icontains=query)
        ).distinct()
    
    context = {
        'patients': patients,
        'query': query,
    }
    return render(request, 'patients/patient_list.html', context)

@login_required
def patient_create(request):
    if request.method == 'POST':
        form = PatientForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('patient_list')
    else:
        form = PatientForm()
    return render(request, 'patients/patient_form.html', {'form': form, 'title': 'Add New Patient'})

@login_required
def patient_edit(request, pk):
    patient = get_object_or_404(Patient, pk=pk)
    if request.method == 'POST':
        form = PatientForm(request.POST, instance=patient)
        if form.is_valid():
            form.save()
            return redirect('patient_list')
    else:
        form = PatientForm(instance=patient)
    return render(request, 'patients/patient_form.html', {'form': form, 'title': 'Edit Patient'})

@login_required
def patient_delete(request, pk):
    patient = get_object_or_404(Patient, pk=pk)
    if request.method == 'POST':
        patient.delete()
        return redirect('patient_list')
    return render(request, 'patients/patient_confirm_delete.html', {'patient': patient})

# Create your views here.
def is_doctor_or_staff(user):
    return user.is_authenticated and (user.role == 'doctor' or user.role == 'staff')

@user_passes_test(is_doctor_or_staff, login_url='/accounts/login/')
def patient_list(request):
    """
    View to display a list of all patients.
    Accessible only to users with the 'doctor' or 'staff' role.
    """
    patients = Patient.objects.all()
    return render(request, 'patients/patient_list.html', {'patients': patients})
