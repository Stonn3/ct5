from rest_framework import viewsets
from .models import Task
from .serializers import TaskSerializer


class TaskViewSet(viewsets.ModelViewSet):
    """
    ViewSet для управления задачами.
    
    Предоставляет стандартные CRUD операции:
    - GET /api/tasks/ - список всех задач
    - POST /api/tasks/ - создание новой задачи
    - GET /api/tasks/<id>/ - получение задачи по ID
    - PUT /api/tasks/<id>/ - полное обновление задачи
    - PATCH /api/tasks/<id>/ - частичное обновление задачи
    - DELETE /api/tasks/<id>/ - удаление задачи
    """
    queryset = Task.objects.all().order_by('-created_at')
    serializer_class = TaskSerializer
