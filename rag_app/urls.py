from django.urls import path
from .views import IndexView, UploadPDF, AskQuestion
from django.views.decorators.csrf import csrf_exempt

urlpatterns = [
    path("", IndexView.as_view(), name="index"),
    path("upload/", csrf_exempt(UploadPDF.as_view()), name="upload"),
    path("ask/", csrf_exempt(AskQuestion.as_view()), name="ask"),
]
