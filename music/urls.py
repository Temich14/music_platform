from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("search/", views.search, name="search"),
    path("track/<int:pk>/", views.track_detail, name="track"),
    path("album/<int:pk>/", views.album_detail, name="album"),
    path("artist/<int:pk>/", views.artist_detail, name="artist"),
    path("track/<int:pk>/like/", views.toggle_like, name="track_like"),

]
