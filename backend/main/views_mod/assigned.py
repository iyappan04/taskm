# from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated, IsAdminUser, AllowAny

from rest_framework import status

from django.contrib.auth.models import User
from main.serializers import taskSerializer, taskSerializerWithAssignee, userSerializers


from main.models import *


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def getCountofTasks(request):
    user = request.user
    data = {
        'my_tasks': Task.objects.filter(created_by=user, assignee__isnull=False).count(),
        'my_tasks_pending': Task.objects.filter(created_by=user, assignee__isnull=False, status='Pending').count(),
        'my_tasks_inprogress': Task.objects.filter(created_by=user, assignee__isnull=False, status='In Progress').count(),
        'my_tasks_completed': Task.objects.filter(created_by=user, assignee__isnull=False, status='Completed').count(),
        # 'i_assigned_tasks': Task.objects.filter(created_by=user, assignee__isnull=False).count()
    }
    return Response(data)
    

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def getUsersList(request):
    user = request.user
    my_tasks = User.objects.exclude(id=user.id)
    data = userSerializers(my_tasks, many=True).data
    return Response({'data':data})


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def getMyTasks(request):
    user = request.user
    my_tasks = Task.objects.filter(created_by=user, assignee__isnull=False)
    data = taskSerializerWithAssignee(my_tasks, many=True).data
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

    
    
    
