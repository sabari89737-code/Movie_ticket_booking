from django.urls import path
from .views import MovieListView, ShowListView

urlpatterns = [
    path("", MovieListView.as_view()),
    path("<int:movie_id>/shows/", ShowListView.as_view()),
]
