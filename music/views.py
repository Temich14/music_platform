from django.shortcuts import render, get_object_or_404, redirect
from .models import TrackLike
from django.contrib.auth.decorators import login_required

from users.forms import AddTrackToCollectionForm
from .models import Track, Album, Artist
from django.db.models import Q


def search(request):
    query = request.GET.get("q", "")
    tracks = albums = artists = []

    if query:
        tracks = Track.objects.filter(title__icontains=query)
        albums = Album.objects.filter(title__icontains=query)
        artists = Artist.objects.filter(name__icontains=query)

    return render(request, "music/search.html", {
        "query": query,
        "tracks": tracks,
        "albums": albums,
        "artists": artists,
    })


def track_detail(request, pk):
    track = get_object_or_404(Track, pk=pk)
    form = None

    if request.user.is_authenticated:
        if request.method == "POST":
            form = AddTrackToCollectionForm(request.user, request.POST)
            if form.is_valid():
                collection = form.cleaned_data["collection"]
                collection.tracks.add(track)
                return redirect("track", pk=pk)
        else:
            form = AddTrackToCollectionForm(request.user)

    return render(request, "music/track.html", {
        "track": track,
        "form": form
    })


def album_detail(request, pk):
    album = get_object_or_404(Album, pk=pk)
    return render(request, "music/album.html", {"album": album})


def artist_detail(request, pk):
    artist = get_object_or_404(Artist, pk=pk)
    albums = Album.objects.filter(artist=artist)
    blocks = artist.bio_blocks.all()
    return render(request, "music/artist.html", {
        "artist": artist,
        "albums": albums,
        "blocks": blocks
    })


@login_required
def toggle_like(request, pk):
    track = get_object_or_404(Track, pk=pk)

    like, created = TrackLike.objects.get_or_create(
        user=request.user,
        track=track
    )

    if not created:
        like.delete()

    return redirect(request.META.get("HTTP_REFERER", "search"))


def home(request):
    albums = Album.objects.select_related("artist").order_by("-release_date")
    artists = Artist.objects.all().order_by("name")

    return render(request, "music/home.html", {
        "albums": albums,
        "artists": artists,
    })
