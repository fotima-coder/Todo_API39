from rest_framework import viewsets, status
from rest_framework.views import APIView
from rest_framework.response import Response
from .serializers import *
from .models import *
from rest_framework.permissions import IsAuthenticated

class TasksAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self,request):
        tasks = Task.objects.filter(user=request.user)
        serializer = TaskSerializer(tasks, many=True)
        return Response(serializer.data)

    def post(self,request):
        serializer = TaskSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save(
            owner=request.user,
        )
        return Response(
            {"message": "Task successfully created",
             "data": serializer.data},
            status=status.HTTP_201_CREATED,
        )

class RegisterAPIView(APIView):
    def post(self,request):
        serializer = UserSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(
            {"message": "User successfully created",
             "data": serializer.data},
        )

class ProfileAPIView(APIView):
    permission_classes = [IsAuthenticated]
    def get(self,request):
        user = self.request.user
        serializer = UserSerializer(user)
        return Response(serializer.data)