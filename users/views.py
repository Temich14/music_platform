from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect

from .forms import CollectionCreateForm, RegisterForm
from .models import Collection


def register(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("home")
    else:
        form = RegisterForm()

    return render(request, "users/register.html", {
        "form": form
    })


@login_required
def collections(request):
    collections = Collection.objects.filter(user=request.user)

    if request.method == "POST":
        form = CollectionCreateForm(request.POST)
        if form.is_valid():
            collection = form.save(commit=False)
            collection.user = request.user
            collection.save()
            return redirect("collections")
    else:
        form = CollectionCreateForm()

    return render(request, "users/collections.html", {
        "collections": collections,
        "form": form
    })
