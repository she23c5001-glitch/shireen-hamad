from django.urls import path
from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("route/<int:route_id>/", views.route, name="route"),
    path("book/<int:route_id>/", views.book, name="book"),
    path("unbook/<int:route_id>/", views.unbook, name="unbook"),
]