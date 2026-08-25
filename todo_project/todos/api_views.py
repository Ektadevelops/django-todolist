from django.shortcuts import get_object_or_404
from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework import status

from .models import Todo
from .serializers import TodoSerializer


@api_view(["GET", "POST"])
def todo_api_list(request):

    if request.method == "GET":
        todos = Todo.objects.all()
        serializer = TodoSerializer(todos, many=True)

        return Response(serializer.data)

    if request.method == "POST":
        serializer = TodoSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()

            return Response(
                serializer.data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

@api_view(["GET", "PUT", "PATCH", "DELETE"])
def todo_api_detail(request, todo_id):
    todo = get_object_or_404(Todo, id=todo_id)

    if request.method == "GET":
        serializer = TodoSerializer(todo)
        return Response(serializer.data)

    if request.method == "PUT":
        serializer = TodoSerializer(todo, data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    if request.method == "PATCH":
        serializer = TodoSerializer(
            todo,
            data=request.data,
            partial=True
        )

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    if request.method == "DELETE":
        todo.delete()

        return Response(
            status=status.HTTP_204_NO_CONTENT
        )