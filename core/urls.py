from django.urls import path
from .views import *

urlpatterns = [
    path("signup/", ManagerSignupView.as_view()),
    path("login/", LoginView.as_view()),
    path("logout/", LogoutView.as_view()),

    path("create-reportee/", CreateReporteeView.as_view()),

    path("tasks/", TaskListCreateView.as_view()),
    path("tasks/<int:pk>/", TaskUpdateView.as_view()),
]
