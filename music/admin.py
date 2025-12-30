from django.contrib import admin
from .models import Artist, Album, Track, ArtistBioBlock

class ArtistBioBlockInline(admin.TabularInline):
    model = ArtistBioBlock
    extra = 1


@admin.register(Artist)
class ArtistAdmin(admin.ModelAdmin):
    list_display = ("name",)
    inlines = [ArtistBioBlockInline]

@admin.register(Album)
class AlbumAdmin(admin.ModelAdmin):
    list_display = ("title", "artist", "release_date")
    list_filter = ("artist",)
    search_fields = ("title",)


@admin.register(Track)
class TrackAdmin(admin.ModelAdmin):
    list_display = ("title", "album", "duration")
    list_filter = ("album",)
    search_fields = ("title",)
