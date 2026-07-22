from django.urls import path
from . import views


urlpatterns = [
    path("api/parts/", views.search_parts),
    path('', views.login_page),
    path('login/', views.login_view),
    path("parts/", views.parts_search_page),
]
