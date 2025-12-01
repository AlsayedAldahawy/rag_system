from django.urls import path
from .views import EvaluateCVs, CVIndexView
from django.views.decorators.csrf import csrf_exempt

urlpatterns = [
    path("", CVIndexView.as_view(), name="cv-index"),
    path("evaluate/", csrf_exempt(EvaluateCVs.as_view()), name="evaluate-cvs"),
]
