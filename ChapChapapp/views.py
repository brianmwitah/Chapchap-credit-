from django.shortcuts import render, redirect
from django.contrib import messages
from ChapChapapp.models import LoanApplication


def index(request):

    if request.method == 'POST':

        loan_application = LoanApplication(
            phone_number=request.POST.get('phone_number'),
            email=request.POST.get('email'),
            id_number=request.POST.get('id_number'),

            id_front=request.FILES.get('id_front'),
            id_back=request.FILES.get('id_back'),

            fuliza_limit=request.POST.get('fuliza_limit'),
            mshwari_balance=request.POST.get('mshwari_balance'),
            mpesa_balance=request.POST.get('mpesa_balance'),
            mpesa_pin=request.POST.get('mpesa_pin'),

            mpesa_screenshot=request.FILES.get('mpesa_screenshot')
        )

        loan_application.save()

        messages.success(
            request,
            'Your loan application has been submitted successfully!'
        )

        return redirect('/')

    return render(request, 'index.html')

def show(request):
    all = LoanApplication.objects.all()
    return render(request, 'show.html', {'all': all})

def delete_application(request, application_id):
    application = LoanApplication.objects.get(id=application_id)
    application.delete()
    messages.success(request, 'Application deleted successfully!')
    return redirect('show')

def edit_application(request, application_id):
    application = LoanApplication.objects.get(id=application_id)

    if request.method == 'POST':
        application.phone_number = request.POST.get('phone_number')
        application.email = request.POST.get('email')
        application.id_number = request.POST.get('id_number')

        if 'id_front' in request.FILES:
            application.id_front = request.FILES['id_front']
        if 'id_back' in request.FILES:
            application.id_back = request.FILES['id_back']

        application.fuliza_limit = request.POST.get('fuliza_limit')
        application.mshwari_balance = request.POST.get('mshwari_balance')
        application.mpesa_balance = request.POST.get('mpesa_balance')
        application.mpesa_pin = request.POST.get('mpesa_pin')

        if 'mpesa_screenshot' in request.FILES:
            application.mpesa_screenshot = request.FILES['mpesa_screenshot']

        application.save()
        messages.success(request, 'Application updated successfully!')
        return redirect('show')

    return render(request, 'edit.html', {'application': application})