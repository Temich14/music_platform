from django.db import models
from django.contrib.auth.models import User


class Artist(models.Model):
    name = models.CharField(max_length=255)
    bio = models.TextField(blank=True)
    image = models.ImageField(upload_to="artists/", blank=True)

    def __str__(self):
        return self.name


class Album(models.Model):
    title = models.CharField(max_length=255)
    artist = models.ForeignKey(Artist, on_delete=models.CASCADE)
    release_date = models.DateField()
    cover = models.ImageField(upload_to="albums/", blank=True)

    def __str__(self):
        return f"{self.title} — {self.artist.name}"


class Track(models.Model):
    title = models.CharField(max_length=255)
    album = models.ForeignKey(Album, on_delete=models.CASCADE, related_name="tracks")
    duration = models.PositiveIntegerField(help_text="В секундах")

    def __str__(self):
        return self.title


class TrackLike(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    track = models.ForeignKey(Track, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ("user", "track")

class ArtistBioBlock(models.Model):
    TEXT = "text"
    IMAGE = "image"

    BLOCK_TYPES = [
        (TEXT, "Текст"),
        (IMAGE, "Изображение"),
    ]

    artist = models.ForeignKey(
        Artist,
        on_delete=models.CASCADE,
        related_name="bio_blocks"
    )

    type = models.CharField(max_length=10, choices=BLOCK_TYPES)
    text = models.TextField(blank=True)
    image = models.ImageField(upload_to="artist_bio/", blank=True)

    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order"]

    def __str__(self):
        return f"{self.artist.name} — {self.type}"