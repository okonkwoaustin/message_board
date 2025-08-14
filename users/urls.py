from django.urls import path
from .views import CustomUserCrationView

urlpatterns = [
    path("signup/", CustomUserCrationView.as_view(), name="signup"),
]