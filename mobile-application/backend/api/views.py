from rest_framework import viewsets, permissions, status, filters
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.parsers import MultiPartParser, FormParser
from django.contrib.auth.models import User
from django_filters.rest_framework import DjangoFilterBackend
from .models import Market, MarketItem, FarmerProfile
from .serializers import (
    MarketSerializer, MarketListSerializer, MarketCreateSerializer,
    MarketItemSerializer, MarketItemCreateSerializer,
    FarmerProfileSerializer, UserSerializer
)

class IsFarmerOrReadOnly(permissions.BasePermission):
    def has_permission(self, request, view):
        if request.method in permissions.SAFE_METHODS:
            return True
        return request.user.is_authenticated
    
    def has_object_permission(self, request, view, obj):
        if request.method in permissions.SAFE_METHODS:
            return True
        return obj.farmer == request.user or obj.created_by == request.user

class MarketViewSet(viewsets.ModelViewSet):
    queryset = Market.objects.all().order_by('market_date', 'start_time')
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['market_date']
    search_fields = ['name', 'location']
    ordering_fields = ['market_date', 'start_time', 'created_at']
    
    def get_serializer_class(self):
        if self.action == 'list':
            return MarketListSerializer
        elif self.action == 'create':
            return MarketCreateSerializer
        return MarketSerializer
    
    def get_permissions(self):
        if self.action == 'create':
            permission_classes = [permissions.IsAuthenticated]
        else:
            permission_classes = [permissions.AllowAny]
        return [permission() for permission in permission_classes]
    
    @action(detail=True, methods=['get'])
    def items(self, request, pk=None):
        market = self.get_object()
        items = market.items.filter(quantity_available__gt=0)
        serializer = MarketItemSerializer(items, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def nearby(self, request):
        lat = request.query_params.get('latitude')
        lng = request.query_params.get('longitude')
        
        if not lat or not lng:
            return Response(
                {'error': 'latitude and longitude parameters required'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        # Simple distance calculation (in production, use GeoDjango or proper distance calculations)
        markets = self.get_queryset().filter(
            latitude__isnull=False,
            longitude__isnull=False
        )
        
        serializer = MarketListSerializer(markets, many=True)
        return Response(serializer.data)

class MarketItemViewSet(viewsets.ModelViewSet):
    serializer_class = MarketItemSerializer
    parser_classes = [MultiPartParser, FormParser]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    filterset_fields = ['market', 'farmer']
    search_fields = ['product_name', 'description']
    
    def get_queryset(self):
        return MarketItem.objects.select_related('market', 'farmer').order_by('-created_at')
    
    def get_serializer_class(self):
        if self.action in ['create', 'update', 'partial_update']:
            return MarketItemCreateSerializer
        return MarketItemSerializer
    
    def get_permissions(self):
        if self.action in ['create', 'update', 'partial_update', 'destroy']:
            permission_classes = [permissions.IsAuthenticated, IsFarmerOrReadOnly]
        else:
            permission_classes = [permissions.AllowAny]
        return [permission() for permission in permission_classes]
    
    def perform_create(self, serializer):
        serializer.save(farmer=self.request.user)

class FarmerProfileViewSet(viewsets.ModelViewSet):
    serializer_class = FarmerProfileSerializer
    parser_classes = [MultiPartParser, FormParser]
    
    def get_queryset(self):
        return FarmerProfile.objects.select_related('user').all()
    
    def get_permissions(self):
        if self.action in ['update', 'partial_update']:
            permission_classes = [permissions.IsAuthenticated]
        else:
            permission_classes = [permissions.AllowAny]
        return [permission() for permission in permission_classes]
    
    @action(detail=False, methods=['get', 'put', 'patch'])
    def me(self, request):
        profile, created = FarmerProfile.objects.get_or_create(user=request.user)
        
        if request.method in ['PUT', 'PATCH']:
            serializer = self.get_serializer(profile, data=request.data, partial=request.method == 'PATCH')
            serializer.is_valid(raise_exception=True)
            serializer.save()
        else:
            serializer = self.get_serializer(profile)
        
        return Response(serializer.data)

class UserViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    @action(detail=False, methods=['get'])
    def me(self, request):
        serializer = self.get_serializer(request.user)
        return Response(serializer.data)
