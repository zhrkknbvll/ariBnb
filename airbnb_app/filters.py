from django_filters import rest_framework as filters

from .models import Property


class PropertyFilter(filters.FilterSet):
    city = filters.NumberFilter(field_name="city_id")
    property_type = filters.CharFilter(field_name="property_choices")
    guests = filters.NumberFilter(field_name="max_quests", lookup_expr="gte")
    price_min = filters.NumberFilter(field_name="price_per_night", lookup_expr="gte")
    price_max = filters.NumberFilter(field_name="price_per_night", lookup_expr="lte")

    class Meta:
        model = Property
        fields = []