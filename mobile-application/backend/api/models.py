from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
import uuid

class Market(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=200)
    location = models.CharField(max_length=500)
    latitude = models.DecimalField(max_digits=10, decimal_places=8, null=True, blank=True)
    longitude = models.DecimalField(max_digits=11, decimal_places=8, null=True, blank=True)
    market_date = models.DateField()
    start_time = models.TimeField()
    end_time = models.TimeField()
    created_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name='created_markets')
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.name} - {self.market_date}"
    
    @property
    def status(self):
        now = timezone.now()
        market_datetime = timezone.make_aware(
            timezone.datetime.combine(self.market_date, self.end_time)
        )
        
        if now.date() < self.market_date:
            return 'upcoming'
        elif now.date() == self.market_date and now.time() <= self.end_time:
            if now.time() >= self.start_time:
                return 'ongoing'
            else:
                return 'upcoming'
        else:
            return 'ended'

class MarketItem(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    market = models.ForeignKey(Market, on_delete=models.CASCADE, related_name='items')
    farmer = models.ForeignKey(User, on_delete=models.CASCADE, related_name='farm_items')
    product_name = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    photo = models.ImageField(upload_to='market_items/', null=True, blank=True)
    quantity_available = models.PositiveIntegerField()
    unit = models.CharField(max_length=50, default='kg')  # kg, pieces, bunch, etc.
    price = models.DecimalField(max_digits=10, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.product_name} - {self.market.name}"
    
    @property
    def is_available(self):
        return self.quantity_available > 0 and self.market.status in ['upcoming', 'ongoing']

class FarmerProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    farm_name = models.CharField(max_length=200, blank=True)
    phone = models.CharField(max_length=20, blank=True)
    bio = models.TextField(blank=True)
    profile_picture = models.ImageField(upload_to='farmer_profiles/', null=True, blank=True)
    is_verified_farmer = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.user.username} - {self.farm_name or 'Farmer'}"
