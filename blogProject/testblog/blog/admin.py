from django.contrib import admin

from .models import BlogCategory,Blog,BlogComment

class BlogCategoryAdmin(admin.ModelAdmin):
    list_dispaly=['name']

class BlogAdmin(admin.ModelAdmin):
    list_display=['title','content','pub_time','category','author']

class BlogCommetAdmin(admin.ModelAdmin):
    list_display=['content','pub_time','author','blog']

admin.site.register(BlogCategory,BlogCategoryAdmin)
admin.site.register(Blog,BlogAdmin)
admin.site.register(BlogComment,BlogCommetAdmin)