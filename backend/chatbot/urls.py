from django.urls import path
from .views import ChatView, ClearMemoryView

urlpatterns = [
    path("chat/", ChatView.as_view(), name="chat"),
    path("clear/", ClearMemoryView.as_view(), name="clear"),
]