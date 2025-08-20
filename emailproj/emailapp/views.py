from django.shortcuts import render
from django.http import HttpResponse
def home(request):
    return HttpResponse("Welcome to the Email App!")
from django.core.mail import send_mail
from .forms import EmailForm
def send_email_view(request):
    if request.method == 'POST':
        form = EmailForm(request.POST)
        if form.is_valid():
            send_mail(
            form.cleaned_data['subject'],
            form.cleaned_data['message'],
            'pranathi@zohomail.in',
            [form.cleaned_data['recipient_email']],
            fail_silently=False,
            )
            return render(request, 'email_sent.html')
        else:
            form = EmailForm()
            return render(request, 'send_email.html', {'form': form})