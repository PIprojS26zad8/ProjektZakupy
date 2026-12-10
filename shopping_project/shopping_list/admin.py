from django.contrib import admin
from .models import Product, ProductSignup, Comment, Vote

admin.site.register(Product)
admin.site.register(ProductSignup)
admin.site.register(Comment)
admin.site.register(Vote)