from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import MinValueValidator, MaxValueValidator
from phonenumber_field.modelfields import PhoneNumberField


class Country(models.Model):
    country_image = models.ImageField(upload_to='country_img')
    country_name = models.CharField(max_length=30, unique=True)

    def __str__(self):
        return self.country_name


class UserProfile(AbstractUser):
    age = models.PositiveSmallIntegerField(validators=[MinValueValidator(18),
                                                       MaxValueValidator(80)],
                                           null=True, blank=True)
    user_image = models.ImageField(upload_to='user_photo', null=True, blank=True)
    country = models.ForeignKey(Country, on_delete=models.CASCADE, null=True, blank=True)
    phone_number = PhoneNumberField(null=True, blank=True)
    RoleChoices = (
        ('quest', 'quest'),
        ('host', 'host'))
    user_role = models.CharField(max_length=20, choices=RoleChoices, default='quest')
    registered_date = models.DateTimeField(auto_now_add=True)
    groups = models.ManyToManyField(
        'auth.Group',
        verbose_name='groups',
        blank=True,
        help_text='The groups this user belongs to.',
        related_name='userprofile_set',
        related_query_name='userprofile',
    )
    user_permissions = models.ManyToManyField(
        'auth.Permission',
        verbose_name='user permissions',
        blank=True,
        help_text='Specific permissions for this user.',
        related_name='userprofile_set',
        related_query_name='userprofile',
    )

    def __str__(self):
        return f'{self.first_name}, {self.last_name}'


class City(models.Model):
    country = models.ForeignKey(Country, on_delete=models.CASCADE, null=True, blank=True)
    city_image = models.ImageField(upload_to='city_images')
    city_name = models.CharField(max_length=100)


def __str__(self):
    return self.city_name


class Rules(models.Model):
    rules_image = models.ImageField(upload_to='rules_images')
    rules_name = models.CharField(max_length=50)

    def __str__(self):
        return self.rules_name


class Property(models.Model):
    property_name = models.CharField(max_length=50)
    country = models.ForeignKey(Country, on_delete=models.CASCADE, related_name='country_properties')
    city = models.ForeignKey(City, on_delete=models.CASCADE, related_name='city_properties')
    address = models.CharField(max_length=100)
    PropertyChoices = (
        ('apartment', 'apartment'),
        ('house', 'house'),
        ('studio', 'studio'))
    property_choices = models.CharField(max_length=20, choices=PropertyChoices, default='apartment')
    property_rules = models.ManyToManyField(Rules)
    max_quests = models.PositiveSmallIntegerField(null=True, blank=True)
    bedrooms = models.PositiveSmallIntegerField(null=True, blank=True)
    bathrooms = models.PositiveSmallIntegerField(null=True, blank=True)
    host = models.ForeignKey(UserProfile, on_delete=models.CASCADE, null=True, blank=True)
    property_stars = models.PositiveSmallIntegerField(choices=[(i, str(i)) for i in range(1, 6)])
    price_per_night = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    created_date = models.DateTimeField(null=True, blank=True)
    description = models.TextField()

    def __str__(self):
        return self.property_name


class PropertyImage(models.Model):
    property = models.ForeignKey(Property, on_delete=models.CASCADE, related_name='property_images')
    property_image = models.ImageField(upload_to='property_images/')

    def __str__(self):
        return f'{self.property}, {self.property_image}'


class Review(models.Model):
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    property = models.ForeignKey(Property, on_delete=models.CASCADE, related_name='property_reviews')
    rating = models.PositiveSmallIntegerField(choices=[(i, str(i)) for i in range(1, 6)])
    comment = models.TextField()
    created_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.user}, {self.property}'


class Booking(models.Model):
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    property = models.ForeignKey(Property, on_delete=models.CASCADE)
    check_in = models.DateField()
    check_out = models.DateField()
    StatusChoices = (
        ('pending', 'pending'),
        ('approved', 'approved'),
        ('rejected', 'rejected'),
        ('cancelled', 'cancelled'))
    property_choices = models.CharField(max_length=20, choices=StatusChoices)
    created_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.user}, {self.property}'
