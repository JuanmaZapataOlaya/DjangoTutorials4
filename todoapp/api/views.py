from rest_framework import generics, permissions 
from .serializers import TodoSerializer, TodoToggleCompleteSerializer
from todo.models import ToDo  # Corrige aquí

class TodoListCreate(generics.ListCreateAPIView): 
    serializer_class = TodoSerializer 
    permission_classes = [permissions.IsAuthenticated]
    def get_queryset(self): 
        user = self.request.user 
        return ToDo.objects.filter(user=user).order_by('-created')  # Corrige aquí
    
    def perform_create(self, serializer): 
        #serializer holds a django model 
        serializer.save(user=self.request.user)

class TodoRetrieveUpdateDestroy(generics.RetrieveUpdateDestroyAPIView): 
    serializer_class = TodoSerializer 
    permission_classes = [permissions.IsAuthenticated] 
    def get_queryset(self): 
        user = self.request.user 
        # user can only update, delete own posts 
        return ToDo.objects.filter(user=user) 
    
class TodoToggleComplete(generics.UpdateAPIView): 
    serializer_class = TodoToggleCompleteSerializer 
    permission_classes = [permissions.IsAuthenticated] 
    def get_queryset(self): 
        user = self.request.user 
        return ToDo.objects.filter(user=user) 
    def perform_update(self,serializer): 
        serializer.instance.completed=not(serializer.instance.completed) 
        serializer.save()