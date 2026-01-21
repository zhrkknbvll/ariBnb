from .models import Country, City, Rules, Property
from modeltranslation.translator import TranslationOptions, register


@register(Country)
class CountryTranslationOptions(TranslationOptions):
    fields = ('country_name',)


@register(City)
class CityTranslationOptions(TranslationOptions):
    fields = ('city_name',)


@register(Rules)
class ServiceTranslationOptions(TranslationOptions):
    fields = ('rules_name',)


@register(Property)
class HotelTranslationOptions(TranslationOptions):
    fields = ('property_name', 'address', 'description')



