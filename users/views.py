from django.views.generic import CreateView
from django.urls import reverse_lazy
from . models import CustomUser
from . forms import CustomUserCreateForm

class CustomUserCrationView(CreateView):
    model = CustomUser
    form_class = CustomUserCreateForm
    template_name = "signup.html"
    success_url = reverse_lazy("home")


