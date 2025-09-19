from django.urls import path
from .views import (HomeView, MovieByGenreView, MovieDetailView, SaveCommentView, MovieCreateView, 
                    update_movie, delete_movie, ProfileView)

urlpatterns = [
    path('', HomeView.as_view(), name="home"),
    path('genre/<int:genre_id>/', MovieByGenreView.as_view(), name="movie_by_genre"),
    path('movie/add/', MovieCreateView.as_view(), name="add_movie"),
    path('movie/<int:pk>/', MovieDetailView.as_view(), name="movie_detail"),
    path('movie/<int:pk>/update/', update_movie, name="update_movie"),
    path('movie/<int:pk>/delete/', delete_movie, name="delete_movie"),
    path('movie/comment/add/<int:movie_id>/', SaveCommentView.as_view(), name="add_comment"),
    path('profile/<str:username>/', ProfileView.as_view(), name="profile"),
]
