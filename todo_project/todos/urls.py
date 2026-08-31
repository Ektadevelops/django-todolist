from django.urls import path
from .api_views import todo_api_list, todo_api_detail, register,login

urlpatterns = [
    path("todos/", todo_api_list),
    path("todos/<int:todo_id>/", todo_api_detail),
    path("auth/register/", register),
    path("auth/login/", login),
]