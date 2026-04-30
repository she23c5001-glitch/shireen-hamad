from django.http import HttpResponse

def index(requet): return
HttpResponse("Bus Network Project")

from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import Route


def index(request):
    routes = Route.objects.all()
    return render(request, "routes/index.html", {
        "routes": routes
    })


def route(request, route_id):
    route = get_object_or_404(Route, pk=route_id)

    return render(request, "routes/route.html", {
        "route": route
    })


@login_required
def book(request, route_id):

    route = get_object_or_404(Route, pk=route_id)

    route.passengers.add(request.user)

    return redirect("route", route_id=route.id)


@login_required
def unbook(request, route_id):

    route = get_object_or_404(Route, pk=route_id)

    route.passengers.remove(request.user)

    return redirect("route", route_id=route.id)