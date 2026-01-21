from django.contrib import admin
from .models import UserProfile, Review, PropertyImage, Booking, Rules, Country, City, Property
from modeltranslation.admin import TranslationAdmin

class BaseTranslationAdmin(TranslationAdmin):
    class Media:
        js = (
            'http://ajax.googleapis.com/ajax/libs/jquery/1.9.1/jquery.min.js',
            'http://ajax.googleapis.com/ajax/libs/jqueryui/1.10.2/jquery-ui.min.js',
            'modeltranslation/js/tabbed_translation_fields.js',
        )
        css = {
            'screen': ('modeltranslation/css/tabbed_translation_fields.css',),
        }
@admin.register(Country)
class CountryAdmin(BaseTranslationAdmin):
    pass

@admin.register(City)
class CityAdmin(BaseTranslationAdmin):
    pass

@admin.register(Rules)
class ServiceAdmin(BaseTranslationAdmin):
    pass

class PropertyImageInline(admin.TabularInline):
    model = PropertyImage
    extra = 1

@admin.register(Property)
class HotelAdmin(BaseTranslationAdmin):
    inlines = [PropertyImageInline]

admin.site.register(UserProfile)
admin.site.register(Review)
admin.site.register(Booking)
