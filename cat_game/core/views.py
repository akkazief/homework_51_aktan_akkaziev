from django.http import HttpResponseRedirect
from django.shortcuts import render

from core.cats_db import CatsDb
from core.services.cat import Cat


def create(request):
    if request.method == "POST":
        CatsDb.cat = Cat(request.POST["name"])
        return HttpResponseRedirect("details")
    return render(request, "create_cat.html")


def details(request):
    cat = CatsDb.cat

    if request.method == "POST":
        action = request.POST.get("action")
        if action == "feed":
            cat.feed()
        elif action == "play":
            cat.play()
        elif action == "sleep":
            cat.sleep()

    context = cat.to_dict()
    return render(request, "details.html", context)