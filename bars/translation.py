from .models import Product, Store, Category, ComboProduct, Contact
from modeltranslation.translator import TranslationOptions,register

@register(Product)
class ProductTranslationOptions(TranslationOptions):
    fields = ('product_name', 'product_description')

@register(Store)
class StoreTranslationOptions(TranslationOptions):
    fields = ('store_name', 'store_description')


@register(Category)
class CategoryTranslationOptions(TranslationOptions):
    fields = ('category_name', )



@register(Contact)
class ContactTranslationOptions(TranslationOptions):
    fields = ('title', )

@register(ComboProduct)
class ComboProductTranslationOptions(TranslationOptions):
    fields = ('combo_name', 'combo_description')