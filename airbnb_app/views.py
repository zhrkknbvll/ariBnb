from rest_framework import mixins, viewsets, generics, status
from rest_framework.decorators import action
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework.filters import SearchFilter, OrderingFilter
from django_filters.rest_framework import DjangoFilterBackend


from .filters import PropertyFilter
from .models import Booking, City, Country, Property, Review, Rules, UserProfile
from .serializers import (
    BookingCreateSerializer,
    BookingSerializer,
    CitySerializer,
    CountryDetailSerializer,
    CountryListSerializer,
    PropertyDetailSerializer,
    PropertyListSerializer,
    ReviewCreateSerializer,
    ReviewSerializer,
    RulesDetailSerializer,
    RulesListSerializer,
    UserProfileDetailSerializer,
    UserProfileListSerializer,
    UserProfileUpdateSerializer,
    UserRegisterSerializer, UserLoginSerializer
)
from rest_framework.response import Response
from rest_framework_simplejwt.views import TokenObtainPairView
from rest_framework_simplejwt.tokens import RefreshToken

class RegisterView(generics.CreateAPIView):
    serializer_class = UserRegisterSerializer

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)


class LoginView(TokenObtainPairView):
    serializer_class = UserLoginSerializer

    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        try:
            serializer.is_valid(raise_exception=True)
        except Exception:
            return Response({"detail": "Неверные учетные данные"}, status=status.HTTP_401_UNAUTHORIZED)

        user = serializer.validated_data
        return Response(serializer.data, status=status.HTTP_200_OK)


class LogoutView(generics.GenericAPIView):
    def post(self, request, *args, **kwargs):
        try:
            refresh_token = request.data["refresh"]
            token = RefreshToken(refresh_token)
            token.blacklist()
            return Response(status=status.HTTP_205_RESET_CONTENT)
        except Exception:
            return Response(status=status.HTTP_400_BAD_REQUEST)

class CountryViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Country.objects.all()

    def get_serializer_class(self):
        return CountryListSerializer if self.action == "list" else CountryDetailSerializer


class CityViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = City.objects.all()
    serializer_class = CitySerializer
    filter_backends = [DjangoFilterBackend, SearchFilter]
    filterset_fields = ["city_name"]
    search_fields = ["city_name"]


class RulesViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Rules.objects.all()

    def get_serializer_class(self):
        return RulesListSerializer if self.action == "list" else RulesDetailSerializer


class PropertyViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Property.objects.all()
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_class = PropertyFilter
    search_fields = ["property_name", "city__city_name"]
    ordering_fields = ["price_per_night", "property_stars", "created_date"]

    def get_serializer_class(self):
        return PropertyListSerializer if self.action == "list" else PropertyDetailSerializer


class UserProfileViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = UserProfile.objects.all()

    def get_serializer_class(self):
        return UserProfileListSerializer if self.action == "list" else UserProfileDetailSerializer

    @action(
        detail=False,
        methods=["get", "put", "patch"],
        permission_classes=[IsAuthenticated],
        url_path="me",
    )
    def me(self, request):
        if request.method == "GET":
            return Response(UserProfileDetailSerializer(request.user, context={"request": request}).data)

        serializer = UserProfileUpdateSerializer(
            request.user,
            data=request.data,
            partial=(request.method == "PATCH"),
            context={"request": request},
        )
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(UserProfileDetailSerializer(request.user, context={"request": request}).data)


class ReviewViewSet(
    mixins.ListModelMixin,
    mixins.CreateModelMixin,
    mixins.RetrieveModelMixin,
    viewsets.GenericViewSet,
):
    queryset = Review.objects.all()

    def get_permissions(self):
        return [IsAuthenticated()] if self.action == "create" else [AllowAny()]

    def get_serializer_class(self):
        return ReviewCreateSerializer if self.action == "create" else ReviewSerializer

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class BookingViewSet(
    mixins.ListModelMixin,
    mixins.CreateModelMixin,
    mixins.RetrieveModelMixin,
    viewsets.GenericViewSet,
):
    serializer_class = BookingSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Booking.objects.filter(user=self.request.user)

    def get_serializer_class(self):
        return BookingCreateSerializer if self.action == "create" else BookingSerializer

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)
