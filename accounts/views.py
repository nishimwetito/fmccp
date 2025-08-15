from django.shortcuts import render

# Create your views here.
def secretary_dashboard(request):
    return render(request, 'accounts/secretary_dashboard.html') 