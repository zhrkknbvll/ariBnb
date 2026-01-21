from rest_framework import serializers

from .models import (
    Booking, City, Country, Property, PropertyImage, Review, Rules, UserProfile,
)

class UserRegisterSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ('first_name', 'username', 'email', 'password', 'country')
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        user = UserProfile.objects.create_user(**validated_data)
        return user

class UserLoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        user = authenticate(**data)
        if user and user.is_active:
            return user
        raise serializers.ValidationError("Неверные учетные данные")

    def to_representation(self, instance):
        refresh = RefreshToken.for_user(instance)
        return {
            'user': {
                'username': instance.username,
                'email': instance.email,
            },
            'access': str(refresh.access_token),
            'refresh': str(refresh),
        }

class CountryListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Country
        fields = ["id", "country_name", "country_image"]


class CountryDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = Country
        fields = "__all__"


class UserProfileListSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ["first_name", "last_name", "user_image", "user_role"]


class UserProfileDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = "__all__"


class CitySerializer(serializers.ModelSerializer):
    class Meta:
        model = City
        fields = ["id", "city_name", "city_image"]


class RulesListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Rules
        fields = ["rules_name", "rules_image"]


class RulesDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = Rules
        fields = "__all__"


class CountryProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = Country
        fields = ["id", "country_name"]


class UserProfileReviewSerializer(serializers.ModelSerializer):
    country = CountryProfileSerializer()

    class Meta:
        model = UserProfile
        fields = ["first_name", "user_image", "country"]


class ReviewSerializer(serializers.ModelSerializer):
    created_date = serializers.DateTimeField(format="%d-%m-%Y %H:%M")
    user = UserProfileReviewSerializer()

    class Meta:
        model = Review
        fields = ["id", "comment", "created_date", "user"]


class PropertyImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = PropertyImage
        fields = ["id", "property_image"]


class PropertyListSerializer(serializers.ModelSerializer):
    property_images = PropertyImageSerializer(many=True, read_only=True)

    class Meta:
        model = Property
        fields = [
            "id", "property_name", "property_images", "property_stars",
            "city", "description", "max_quests", "bedrooms", "bathrooms",
        ]


class PropertyDetailSerializer(serializers.ModelSerializer):
    property_images = PropertyImageSerializer(many=True, read_only=True)
    property_rules = RulesListSerializer(many=True, read_only=True)
    reviews = ReviewSerializer(source="property_reviews", many=True, read_only=True)

    class Meta:
        model = Property
        fields = [
            "property_name",
            "country",
            "city",
            "address",
            "property_stars",
            "property_images",
            "description",
            "property_rules",
            "reviews",
            "max_quests",
            "bedrooms",
            "bathrooms",
        ]


class BookingSerializer(serializers.ModelSerializer):
    class Meta:
        model = Booking
        fields = "__all__"


class UserProfileUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = [
            "first_name",
            "last_name",
            "user_image",
            "country",
            "phone_number",
            "age",
        ]


class ReviewCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = ["property", "rating", "comment"]


class BookingCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Booking
        fields = ["property", "check_in", "check_out", "property_choices"]
