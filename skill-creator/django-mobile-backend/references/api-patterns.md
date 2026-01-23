# API Design Patterns for Mobile Apps

## RESTful API Design

### Standard Endpoints

```
GET    /api/resource/          # List items
POST   /api/resource/          # Create item
GET    /api/resource/{id}/     # Get single item
PUT    /api/resource/{id}/     # Update item
PATCH  /api/resource/{id}/     # Partial update
DELETE /api/resource/{id}/     # Delete item
```

### Response Format

```json
{
  "count": 100,
  "next": "http://api.example.com/resource/?page=2",
  "previous": null,
  "results": [
    {
      "id": 1,
      "name": "Example",
      "created_at": "2024-01-01T00:00:00Z"
    }
  ]
}
```

## Authentication Patterns

### JWT Token Structure

```json
{
  "access": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9...",
  "refresh": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9...",
  "user": {
    "id": 1,
    "username": "john_doe",
    "email": "john@example.com"
  }
}
```

### Error Responses

```json
{
  "error": "Invalid credentials",
  "code": "auth_failed",
  "details": {
    "username": ["This field is required."]
  }
}
```

## Mobile-Specific Patterns

### Pagination for Mobile

```python
# Django settings
REST_FRAMEWORK = {
    'DEFAULT_PAGINATION_CLASS': 'rest_framework.pagination.PageNumberPagination',
    'PAGE_SIZE': 20,  # Optimize for mobile data usage
}
```

### Image Upload

```python
class ProfileImageViewSet(viewsets.ModelViewSet):
    @action(detail=True, methods=['post'])
    def upload_image(self, request, pk=None):
        file = request.FILES.get('image')
        # Process image
        return Response({'status': 'image uploaded'})
```

### Push Notifications

```python
# Device token registration
class DeviceTokenViewSet(viewsets.ModelViewSet):
    serializer_class = DeviceTokenSerializer
    
    def perform_create(self, serializer):
        serializer.save(user=self.request.user)
```

## Data Validation

### Mobile Input Validation

```python
class MobileUserSerializer(serializers.ModelSerializer):
    phone_number = serializers.RegexField(
        regex=r'^\+?1?\d{9,15}$',
        error_messages={"invalid": "Enter a valid phone number."}
    )
    
    def validate_password(self, value):
        if len(value) < 8:
            raise serializers.ValidationError("Password too short")
        return value
```

## Caching Strategies

### Redis Caching for Mobile

```python
from django.core.cache import cache

def get_user_feed(user_id):
    cache_key = f'user_feed_{user_id}'
    feed = cache.get(cache_key)
    if not feed:
        feed = generate_feed(user_id)
        cache.set(cache_key, feed, timeout=300)  # 5 minutes
    return feed
```

## Rate Limiting

### Mobile API Rate Limiting

```python
# settings.py
REST_FRAMEWORK = {
    'DEFAULT_THROTTLE_CLASSES': [
        'rest_framework.throttling.AnonRateThrottle',
        'rest_framework.throttling.UserRateThrottle'
    ],
    'DEFAULT_THROTTLE_RATES': {
        'anon': '100/hour',
        'user': '1000/hour'
    }
}
```

## Offline Support

### Sync Patterns

```python
class SyncViewSet(viewsets.ModelViewSet):
    @action(detail=False, methods=['get'])
    def sync_data(self, request):
        last_sync = request.GET.get('last_sync')
        # Return only updated data
        return Response(get_updated_data(last_sync))
```

## Error Handling

### Mobile-Friendly Errors

```python
class MobileAPIView(APIView):
    def handle_exception(self, exc):
        response = super().handle_exception(exc)
        response.data = {
            'success': False,
            'error': str(exc),
            'code': response.status_code
        }
        return response
```
