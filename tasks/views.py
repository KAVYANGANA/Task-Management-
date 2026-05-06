from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from .models import Task
from .serializers import TaskSerializer
from .permissions import IsAdminOrOwner



class TaskViewSet(viewsets.ModelViewSet):
    serializer_class = TaskSerializer
    permission_classes = [IsAuthenticated,IsAdminOrOwner]

    def get_queryset(self):
        user = self.request.user

        if user .is_superuser or user.role.lower() == 'admin':
            return Task.objects.select_related('created_by').all()

        return Task.objects.select_related('created_by').filter(created_by=user)

    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)

    filterset_fields = ['status', 'priority']
    search_fields = ['title']
    ordering_fields = ['due_date', 'created_at']