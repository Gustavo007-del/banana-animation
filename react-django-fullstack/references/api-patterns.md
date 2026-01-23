# API Design Patterns

## RESTful API Conventions

### Response Format
```json
{
  "success": true,
  "data": {},
  "message": "Operation completed successfully",
  "pagination": {
    "page": 1,
    "limit": 20,
    "total": 100,
    "pages": 5
  }
}
```

### Error Response Format
```json
{
  "success": false,
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "Invalid input data",
    "details": {
      "field_name": ["This field is required."]
    }
  }
}
```

## Common Endpoints

### Authentication
```
POST /api/auth/login/
POST /api/auth/logout/
POST /api/auth/refresh/
POST /api/auth/register/
GET  /api/auth/profile/
PUT  /api/auth/profile/
```

### CRUD Operations
```
GET    /api/resource/          # List with pagination
POST   /api/resource/          # Create new
GET    /api/resource/{id}/     # Retrieve single
PUT    /api/resource/{id}/     # Update
PATCH  /api/resource/{id}/     # Partial update
DELETE /api/resource/{id}/     # Delete
```

### Bulk Operations
```
POST /api/resource/bulk/       # Bulk create
PUT  /api/resource/bulk/       # Bulk update
DELETE /api/resource/bulk/     # Bulk delete
```

## Caching Strategies

### Cache Keys
- `user_{id}`: User profile data
- `resource_list_{page}_{filters}`: Paginated lists
- `resource_{id}`: Single resource
- `stats_{type}_{period}`: Aggregated data

### Cache TTL
- User sessions: 1 hour
- Static data: 24 hours
- Real-time data: 5 minutes
- Search results: 30 minutes

## Rate Limiting

### Implementation
```python
# Using django-ratelimit
from django_ratelimit.decorators import ratelimit

@ratelimit(key='ip', rate='100/h', method='GET')
@ratelimit(key='user', rate='1000/h', method='POST')
def api_view(request):
    pass
```

### Limits by Endpoint
- Authentication: 10 requests/minute
- Search: 100 requests/minute
- CRUD: 1000 requests/hour
- File upload: 10 requests/hour
