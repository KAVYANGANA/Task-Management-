from rest_framework.permissions import BasePermission


class IsAdminOrOwner(BasePermission):

    def has_object_permission(self, request, view, obj):

        if request.user.is_superuser or request.user.role.lower() == 'admin':
            return True

        return obj.created_by == request.user