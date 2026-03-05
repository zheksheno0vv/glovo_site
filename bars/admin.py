from django.contrib import admin
from .models import *
from modeltranslation.admin import TranslationAdmin

@admin.register(Product, Category, Contact, ComboProduct, Store)
class ProductAdmin(TranslationAdmin):
    class Media:
        js = (
            'http://ajax.googleapis.com/ajax/libs/jquery/1.9.1/jquery.min.js',
            'http://ajax.googleapis.com/ajax/libs/jqueryui/1.10.2/jquery-ui.min.js',
            'modeltranslation/js/tabbed_translation_fields.js',
        )
        css = {
            'screen': ('modeltranslation/css/tabbed_translation_fields.css',),
        }

admin.site.register(UserProfile)
admin.site.register(ProductPhotos)
admin.site.register(Order)
admin.site.register(Courier)
admin.site.register(Review)
admin.site.register(CourierReview)
admin.site.register(Cart)
admin.site.register(CartItem)
admin.site.register(ComboImage)
