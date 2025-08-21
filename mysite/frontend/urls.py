from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('login/', views.login_view, name='login'),
    path('for-organizations/', views.for_organizations_view, name='for-organizations'),
    path('for-participants/', views.for_participants_view, name='for-participants'),
]