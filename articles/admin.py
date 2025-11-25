from django.contrib import admin
from .models import Article, RangersReport, TroubadourEntry, OldEphraimSession


class ArticleAdmin(admin.ModelAdmin):
    list_display = ('title', 'date_published', 'featured')
    list_filter = ('date_published', 'featured')
    search_fields = ('title', 'content')
    list_editable = ('featured',)

    def save_model(self, request, obj, form, change):
        if obj.featured:
            Article.objects.exclude(pk=obj.pk).update(featured=False)
        super().save_model(request, obj, form, change)

class OldEphraimSessionAdmin(admin.ModelAdmin):
    list_display = ('title', 'date_published', 'drive_url')
    search_fields = ('title', 'description')

admin.site.register(Article, ArticleAdmin)
admin.site.register(RangersReport)
admin.site.register(TroubadourEntry)
admin.site.register(OldEphraimSession, OldEphraimSessionAdmin)