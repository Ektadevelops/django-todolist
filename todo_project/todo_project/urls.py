from django.contrib import admin
from django.urls import path,include
from todos.views import home, todo_list, todo_create,todo_update, todo_delete

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", home),
    path("todos/", todo_list),
    path("todos/create/", todo_create),
    path("todos/<int:todo_id>/edit/", todo_update),
    path("todos/<int:todo_id>/delete/", todo_delete),
    path("api/", include("todos.urls")),
]