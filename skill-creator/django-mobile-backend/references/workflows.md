# Development Workflows

## Full-Stack Mobile App Development

### 1. Project Setup Workflow

```bash
# Step 1: Create backend
python scripts/create_django_project.py myapp
cd myapp
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser

# Step 2: Create frontend (in separate terminal)
cd ../
python scripts/create_expo_app.py MyApp http://localhost:8000
cd MyApp
npm install
```

### 2. Development Workflow

#### Backend Development Cycle

1. **Model Development**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

2. **API Testing**
   - Use Django REST Framework browsable API
   - Test with Postman/Insomnia
   - Verify authentication flow

3. **Frontend Integration**
   - Start backend: `python manage.py runserver`
   - Start frontend: `npm start`
   - Test on device with Expo Go

#### Frontend Development Cycle

1. **Component Development**
   - Create screens in `screens/` directory
   - Update navigation in `navigation/AppNavigator.js`
   - Test on device/emulator

2. **API Integration**
   - Add API functions to `services/api.js`
   - Test authentication flow
   - Handle loading states and errors

### 3. Testing Workflow

#### Backend Testing

```bash
# Run tests
python manage.py test

# Test specific app
python manage.py test app_name

# Test with coverage
coverage run --source='.' manage.py test
coverage report
```

#### Frontend Testing

```bash
# Run tests
npm test

# Test on specific device
npx expo start --ios
npx expo start --android
```

### 4. Deployment Workflow

#### Backend Deployment

1. **Environment Setup**
   ```bash
   # Production requirements
   pip install gunicorn psycopg2-binary
   ```

2. **Settings Configuration**
   - Update `ALLOWED_HOSTS`
   - Configure database settings
   - Set up environment variables

3. **Static Files**
   ```bash
   python manage.py collectstatic
   ```

#### Frontend Deployment

```bash
# Build for production
expo build:android
expo build:ios

# Or use EAS Build
eas build --platform android
eas build --platform ios
```

## Feature Development Workflow

### Adding New Features

1. **Backend First**
   - Create models
   - Add serializers
   - Implement viewsets
   - Update URLs
   - Test API endpoints

2. **Frontend Integration**
   - Create API functions
   - Build UI components
   - Add navigation
   - Test on device

3. **Integration Testing**
   - Test complete user flow
   - Verify error handling
   - Check performance

### Code Review Checklist

#### Backend Review

- [ ] Models have proper fields and constraints
- [ ] Serializers validate input correctly
- [ ] ViewSets have appropriate permissions
- [ ] API responses follow consistent format
- [ ] Error handling is comprehensive
- [ ] Database migrations are safe

#### Frontend Review

- [ ] Components are reusable
- [ ] Navigation flow is logical
- [ ] API calls handle errors properly
- [ ] Loading states are implemented
- [ ] UI is responsive and accessible
- [ ] Performance is optimized

## Troubleshooting Workflow

### Common Issues

#### CORS Issues

1. **Check Django Settings**
   ```python
   CORS_ALLOWED_ORIGINS = [
       "http://localhost:19006",
       "exp://192.168.1.*:19000",
   ]
   ```

2. **Verify Frontend URL**
   - Ensure correct backend URL in `services/api.js`
   - Check if backend is accessible from device

#### Authentication Issues

1. **Token Storage**
   - Check AsyncStorage contents
   - Verify token refresh logic
   - Test token expiration handling

2. **API Response Format**
   - Ensure consistent response format
   - Check error message structure

#### Performance Issues

1. **Backend Optimization**
   - Add database indexes
   - Implement caching
   - Use pagination

2. **Frontend Optimization**
   - Implement lazy loading
   - Optimize images
   - Use memoization

## Maintenance Workflow

### Regular Updates

#### Backend Maintenance

```bash
# Update dependencies
pip freeze > requirements.txt

# Database maintenance
python manage.py migrate
python manage.py collectstatic --noinput
```

#### Frontend Maintenance

```bash
# Update dependencies
npm update

# Clean cache
npx expo start --clear
```

### Monitoring

#### Backend Monitoring

- Monitor API response times
- Track error rates
- Check database performance
- Monitor server resources

#### Frontend Monitoring

- Track app crashes
- Monitor API call failures
- Check user engagement metrics
- Monitor app performance

## Team Collaboration

### Git Workflow

```bash
# Feature branch workflow
git checkout -b feature/new-feature
# Make changes
git add .
git commit -m "feat: add new feature"
git push origin feature/new-feature
# Create pull request
```

### Code Standards

#### Backend Standards

- Follow PEP 8 style guide
- Use descriptive variable names
- Add docstrings to functions
- Write unit tests

#### Frontend Standards

- Follow React Native best practices
- Use TypeScript when possible
- Implement proper error boundaries
- Follow accessibility guidelines

## Documentation Workflow

### API Documentation

- Use Django REST Framework auto-documentation
- Document custom endpoints
- Provide example requests/responses
- Include authentication examples

### Frontend Documentation

- Document component props
- Provide usage examples
- Document navigation structure
- Include setup instructions
