from django.http import HttpResponse
from django.shortcuts import redirect, render, get_object_or_404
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

def todo_update(request, todo_id):
    todo = get_object_or_404(Todo, id=todo_id)

    if request.method == "POST":
        todo.title = request.POST.get("title")
        todo.completed = request.POST.get("completed") == "on"

        todo.save()

        return redirect("/todos/")

    return render(request, "todos/update.html", {"todo": todo})

def todo_delete(request, todo_id):
    todo = get_object_or_404(Todo, id=todo_id)

    if request.method == "POST":
        todo.delete()
        return redirect("/todos/")

    return render(request, "todos/delete.html", {"todo": todo})