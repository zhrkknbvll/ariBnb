from django.urls import include, path
from rest_framework.routers import SimpleRouter

from .views import (
    BookingViewSet,
    CityViewSet,
    CountryViewSet,
    PropertyViewSet,
    ReviewViewSet,
    RulesViewSet,
    UserProfileViewSet,
    RegisterView, LoginView, LogoutView
)

router = SimpleRouter()
router.register(r"countries", CountryViewSet, basename="country")
router.register(r"cities", CityViewSet, basename="city")
router.register(r"rules", RulesViewSet, basename="rules")
router.register(r"properties", PropertyViewSet, basename="property")
router.register(r"users", UserProfileViewSet, basename="user")
router.register(r"reviews", ReviewViewSet, basename="review")
router.register(r"bookings", BookingViewSet, basename="booking")

urlpatterns = [
    path("", include(router.urls)),
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', LoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout')
]



