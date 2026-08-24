from django.contrib import admin
from django.urls import path
from todos.views import home, todo_list, todo_create

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", home),
    path("todos/", todo_list),
    path("todos/create/", todo_create)
]