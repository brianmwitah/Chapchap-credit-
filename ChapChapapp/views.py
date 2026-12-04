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