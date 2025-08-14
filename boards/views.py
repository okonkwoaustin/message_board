from django.shortcuts import render
from . models import MessageBoard

def home(request):
    all_message = MessageBoard.objects.all()
    return render(request, "boards/home.html", {"all_message": all_message})
