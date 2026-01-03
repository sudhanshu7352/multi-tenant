from rest_framework.response import Response
from rest_framework import generics, status, permissions
from rest_framework.views import APIView
from django.contrib.auth import authenticate, login, logout

from core.throttles import TaskCreateThrottle, AuthRateThrottle
from .models import Task, TaskStatus, Roles
from .serializers import *
from .permissions import *
from rest_framework.exceptions import PermissionDenied
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
from rest_framework.permissions import AllowAny

from rest_framework.authentication import BaseAuthentication

class CsrfExemptSessionAuthentication(BaseAuthentication):
    def authenticate(self, request):
        return None

class ManagerSignupView(generics.CreateAPIView):
    serializer_class = SignupSerializer
    permission_classes = [permissions.AllowAny]

    def perform_create(self, serializer):
        if serializer.validated_data.get("role") != Roles.MANAGER:
            raise PermissionDenied("Only managers can signup directly.")
        serializer.save()

@method_decorator(csrf_exempt, name="dispatch")
class LoginView(APIView):
    throttle_classes=[AuthRateThrottle]
    # serializer_class = SignupSerializer
    authentication_classes = [CsrfExemptSessionAuthentication]
    permission_classes = [AllowAny]

    def post(self, request):
        username = request.data.get("username")
        password = request.data.get("password")

        user = authenticate(username=username, password=password)

        if user is None:
            return Response({"detail": "Invalid credentials"}, status=401)

        login(request, user)
        return Response({"detail": "Login successful"})


class LogoutView(generics.GenericAPIView):
    def post(self, request):
        logout(request)
        return Response({"msg": "Logged out"})


class CreateReporteeView(generics.CreateAPIView):
    serializer_class = ReporteeCreateSerializer
    permission_classes = [IsManager]


class TaskListCreateView(generics.ListCreateAPIView):
    throttle_classes = [TaskCreateThrottle]
    serializer_class = TaskSerializer

    def get_queryset(self):
        user = self.request.user
        if user.role == Roles.MANAGER:
            return Task.objects.filter(company=user.company, is_deleted=False)
        return Task.objects.filter(assigned_to=user, is_deleted=False)

    def perform_create(self, serializer):
        user = self.request.user
        if user.role != Roles.MANAGER:
            raise PermissionDenied("Only manager can create tasks")
        serializer.save()


class TaskUpdateView(generics.UpdateAPIView):
    queryset = Task.objects.all()
    serializer_class = TaskSerializer

    def perform_update(self, serializer):
        user = self.request.user
        task = self.get_object()

        if user.company != task.company:
            raise PermissionDenied("Cross company access denied")

        if user.role == Roles.REPORTEE and serializer.validated_data.get("status") != TaskStatus.COMPLETED:
            raise PermissionDenied("Reportee can only mark completed")

        serializer.save()
