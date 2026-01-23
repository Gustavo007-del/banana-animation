from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Market, MarketItem, FarmerProfile

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'first_name', 'last_name']
        read_only_fields = ['id']

class FarmerProfileSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    
    class Meta:
        model = FarmerProfile
        fields = ['user', 'farm_name', 'phone', 'bio', 'profile_picture', 'is_verified_farmer']
        read_only_fields = ['is_verified_farmer']

class MarketItemSerializer(serializers.ModelSerializer):
    farmer = UserSerializer(read_only=True)
    is_available = serializers.ReadOnlyField()
    
    class Meta:
        model = MarketItem
        fields = ['id', 'product_name', 'description', 'photo', 'quantity_available', 
                 'unit', 'price', 'farmer', 'is_available', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']

class MarketSerializer(serializers.ModelSerializer):
    items = MarketItemSerializer(many=True, read_only=True)
    created_by = UserSerializer(read_only=True)
    status = serializers.ReadOnlyField()
    
    class Meta:
        model = Market
        fields = ['id', 'name', 'location', 'latitude', 'longitude', 'market_date', 
                 'start_time', 'end_time', 'created_by', 'status', 'items', 'created_at']
        read_only_fields = ['id', 'created_by', 'created_at']

class MarketListSerializer(serializers.ModelSerializer):
    items_count = serializers.SerializerMethodField()
    status = serializers.ReadOnlyField()
    
    class Meta:
        model = Market
        fields = ['id', 'name', 'location', 'market_date', 'start_time', 'end_time', 
                 'status', 'items_count']
        read_only_fields = ['id']
    
    def get_items_count(self, obj):
        return obj.items.count()

class MarketItemCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = MarketItem
        fields = ['product_name', 'description', 'photo', 'quantity_available', 
                 'unit', 'price']
    
    def create(self, validated_data):
        market_id = self.context['market_id']
        farmer = self.context['request'].user
        validated_data['market_id'] = market_id
        validated_data['farmer'] = farmer
        return super().create(validated_data)

class MarketCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Market
        fields = ['name', 'location', 'latitude', 'longitude', 'market_date', 
                 'start_time', 'end_time']
        read_only_fields = ['id']
    
    def create(self, validated_data):
        validated_data['created_by'] = self.context['request'].user
        return super().create(validated_data)
