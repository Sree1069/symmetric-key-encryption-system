from django.urls import path
from . import views

urlpatterns = [
    path('', views.start_page, name='start'),       # First page
    path('encrypt/', views.encrypt_view, name='encrypt'),  # Main page
]