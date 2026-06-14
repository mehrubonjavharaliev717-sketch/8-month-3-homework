from django.urls import path

from .views import ConstructionApiView, BuildingApiView, CommentApiView


urlpatterns = [
    path('constructions/', ConstructionApiView.as_view()),
    path('constructions/<int:pk>/', ConstructionApiView.as_view()),

    path('buildings/', BuildingApiView.as_view()),
    path('buildings/<int:pk>/', BuildingApiView.as_view()),

    path('comments/', CommentApiView.as_view()),
    path('comments/<int:pk>/', CommentApiView.as_view()),
]