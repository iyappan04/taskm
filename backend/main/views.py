from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework_simplejwt.authentication import JWTAuthentication

from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated, IsAdminUser, AllowAny

from django.contrib.auth.hashers import make_password
from rest_framework import status

from django.contrib.auth.models import User
from main.serializers import userSerializersWithToken, taskSerializer


from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from rest_framework_simplejwt.views import TokenObtainPairView

from main.models import *


class MyTokenObtainPairSerializer(TokenObtainPairSerializer):
    def validate(self, attrs):
        
        data = super().validate(attrs)
        
        serializer = userSerializersWithToken(self.user).data
        for k, v in serializer.items():
            data[k] = v
        return data
    
    
class MyTokenObtainPairView(TokenObtainPairView):
    serializer_class = MyTokenObtainPairSerializer



class Home(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def get(self, request):
        content = {'message': 'Hello, World!'}
        return Response(content)
    
    

@api_view(['post'])
@permission_classes([AllowAny])
def registerUser(request):
    data = request.data
    try:
        user = User.objects.create(
            first_name = data['name'],
            username = data['email'],
            email = data['email'],
            password = make_password(data['password']) 
        )
        serializer = userSerializersWithToken(user, many=False)
        return Response(serializer.data)
    except:
        message = {'detail': 'User with this email already exists'}
        return Response(message, status=status.HTTP_400_BAD_REQUEST) 
    

@api_view(['GET'])
@permission_classes([IsAdminUser])
def getadminCountofTasks(request):
    data = {
        'tasks': Task.objects.all().count(),
        'users': User.objects.all().count()
        # 'i_assigned_tasks': Task.objects.filter(created_by=user, assignee__isnull=False).count()
    }
    return Response(data)
    

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def getCountofTasks(request):
    user = request.user
    data = {
        'my_tasks': Task.objects.filter(created_by=user, assignee__isnull=True).count(),
        'my_tasks_pending': Task.objects.filter(created_by=user, assignee__isnull=True, status='Pending').count(),
        'my_tasks_inprogress': Task.objects.filter(created_by=user, assignee__isnull=True, status='In Progress').count(),
        'my_tasks_completed': Task.objects.filter(created_by=user, assignee__isnull=True, status='Completed').count(),
        # 'i_assigned_tasks': Task.objects.filter(created_by=user, assignee__isnull=False).count()
    }
    return Response(data)
    
    

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def getMyTasks(request):
    user = request.user
    my_tasks = Task.objects.filter(created_by=user, assignee__isnull=True)
    data = taskSerializer(my_tasks, many=True).data
    return Response({'data':data})



@api_view(['GET'])
@permission_classes([IsAuthenticated])
def getMyAssignedTasks(request):
    # user = request.user
    my_tasks = Task.objects.filter(assignee=request.user)
    data = taskSerializer(my_tasks, many=True).data
    return Response({'data':data})


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def createTask(request):
    data = request.data.copy()
    data['created_by'] = request.user.id  
    serializer = taskSerializer(data=data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def patch_task(request, pk):
    try:
        task = Task.objects.get(pk=pk)
    except Task.DoesNotExist:
        return Response({'detail': 'Task not found'}, status=status.HTTP_404_NOT_FOUND)

    if task.created_by != request.user:
        return Response({'detail': 'Not authorized to update this task'}, status=status.HTTP_403_FORBIDDEN)

    serializer = taskSerializer(task, data=request.data, partial=True)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_200_OK)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def get_task(request, pk):
    try:
        task = Task.objects.get(pk=pk)
        task_data = taskSerializer(task, many=False).data
        return Response(task_data, status=status.HTTP_200_OK)
    except Task.DoesNotExist:
        return Response({'detail': 'Task not found'}, status=status.HTTP_404_NOT_FOUND)
    
    
@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def delete_task(request, pk):
    try:
        task = Task.objects.get(pk=pk)
        if task.created_by != request.user:
            return Response({'detail': 'Not authorized to update this task'}, status=status.HTTP_403_FORBIDDEN)
        # Task.objects.delete(id=pk)
        task.delete()
        return Response({'detail': 'Your Task Deleted'}, status=status.HTTP_200_OK)
    except Task.DoesNotExist:
        return Response({'detail': 'Task not found'}, status=status.HTTP_404_NOT_FOUND)

    
    
    
