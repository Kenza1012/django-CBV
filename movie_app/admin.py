from django.contrib import admin
from .models import Movie
from django.utils.html import format_html

@admin.register(Movie)
class MovieAdmin(admin.ModelAdmin):
    # colonnes visibles dans la liste
    list_display = ('title', 'release_year', 'new', 'image_preview')

    # rendre le champ 'new' modifiable directement depuis la liste
    list_editable = ('new',)

    # rendre le titre cliquable
    list_display_links = ('title',)

    # activer la recherche
    search_fields = ('title', 'description')

    # filtres latéraux
    list_filter = ('release_year', 'new')

    # pagination : 10 films par page
    list_per_page = 2

    # champ image_preview en lecture seule
    readonly_fields = ('image_preview',)

    # méthode pour afficher un aperçu de l’image
    def image_preview(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" width="100" height="100" style="object-fit:cover;border-radius:8px;" />',
                obj.image.url
            )
        return "(Aucune image)"
    image_preview.short_description = "Aperçu de l’image"

