from django.shortcuts import render

def index(request):
    return render(request, 'index.html')

def login_view(request):
    return render(request, 'login.html')

def for_organizations_view(request):
    return render(request, 'for_organizations.html')

def for_participants_view(request):
    return render(request, 'for_participants.html')