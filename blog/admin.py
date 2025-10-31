from django.contrib import admin
from .models import Post, Tag

# Register your models here.
admin.site.register(Post)

class PostAdmin(admin.ModelAdmin):
    list_display = ['title','date_posted']

admin.site.register(Tag)    