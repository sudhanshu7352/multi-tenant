from rest_framework.permissions import BasePermission
from .models import Roles

class IsManager(BasePermission):
    def has_permission(self, request, view):
        return request.user.role == Roles.MANAGER


class IsSameCompany(BasePermission):
    def has_object_permission(self, request, view, obj):
        return obj.company == request.user.company
