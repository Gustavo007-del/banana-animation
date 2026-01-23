# Farmers Market Mobile App

A complete mobile application for local farmers' day markets with React Native frontend and Django backend.

## Features

- **Market Listings**: View all active market locations with dates, times, and status
- **Market Details**: See available items, prices, and farmer information for each market
- **Farmer Dashboard**: Add, update, and manage farm products
- **Authentication**: Secure user registration and login system
- **Image Upload**: Add photos to farm products
- **Real-time Status**: Markets show as upcoming, ongoing, or ended

## Quick Start

### Backend Setup

1. Navigate to the backend directory:
   ```bash
   cd mobile-application/backend
   ```

2. Create and activate virtual environment:
   ```bash
   python -m venv venv
   venv\Scripts\activate  # On Windows
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Run migrations:
   ```bash
   python manage.py migrate
   ```

5. Create a superuser:
   ```bash
   python manage.py createsuperuser
   ```

6. Start the server:
   ```bash
   python manage.py runserver 127.0.0.1:8001
   ```

### Frontend Setup

1. Navigate to the mobile app directory:
   ```bash
   cd mobile-application/mobile-app
   ```

2. Install dependencies:
   ```bash
   npm install
   ```

3. Start the development server:
   ```bash
   npm start
   ```

4. Scan the QR code with Expo Go app on your mobile device

## API Endpoints

### Authentication
- `POST /api/auth/login/` - User login
- `GET /api/users/me/` - Get current user

### Markets
- `GET /api/markets/` - List all markets
- `POST /api/markets/` - Create new market (authenticated)
- `GET /api/markets/{id}/` - Get market details
- `GET /api/markets/{id}/items/` - Get items for a specific market

### Market Items
- `GET /api/market-items/` - List all items
- `POST /api/market-items/` - Create new item (authenticated)
- `PUT /api/market-items/{id}/` - Update item (authenticated)
- `DELETE /api/market-items/{id}/` - Delete item (authenticated)

### Farmer Profiles
- `GET /api/farmer-profiles/me/` - Get current farmer profile
- `PATCH /api/farmer-profiles/me/` - Update farmer profile

## Testing

Run the API test script to verify backend functionality:
```bash
cd mobile-application/backend
python test_api.py
```

## Project Structure

```
mobile-application/
├── backend/                 # Django REST API
│   ├── api/                # Main app with models, views, serializers
│   ├── backend/            # Django project settings
│   ├── manage.py
│   └── requirements.txt
└── mobile-app/             # React Native app
    ├── app/                # Expo Router screens
    ├── services/           # API integration
    ├── contexts/           # React contexts
    └── package.json
```

## Usage

1. **For General Users**:
   - Browse markets without login
   - View market details and available items
   - See product prices and farmer information

2. **For Farmers**:
   - Register for an account
   - Create or join market locations
   - Add products with photos, quantities, and prices
   - Update or remove items as needed

## Development Notes

- Backend runs on `http://localhost:8001`
- Frontend runs on `http://localhost:8081` (web) or Expo Go (mobile)
- Uses Django REST Framework with Token authentication
- React Native with Expo for cross-platform mobile development
- Image uploads handled with Django's ImageField
- CORS configured for mobile app access

## Future Enhancements

- [ ] Push notifications for market updates
- [ ] Location-based market discovery
- [ ] In-app messaging between farmers and buyers
- [ ] Payment integration
- [ ] Market analytics dashboard
- [ ] Multi-language support
