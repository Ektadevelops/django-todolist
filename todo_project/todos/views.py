from django.http import HttpResponse
from django.shortcuts import redirect, render
from .models import Todo


def home(request):
    return HttpResponse("Hello from Todo App!")


def todo_list(request):
    todos = Todo.objects.all()

    response = ""

    for todo in todos:
        response += f"{todo.id}. {todo.title} - {todo.completed}<br>"

    return HttpResponse(response)


def todo_create(request):
    if request.method == "POST":
        title = request.POST.get("title")

        Todo.objects.create(title=title)

        return redirect("/todos/")

    return render(request, "todos/create.html")