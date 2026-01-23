# Network Configuration for Farmers Market App

## Finding Your IP Address

### Windows
```cmd
ipconfig
```
Look for "IPv4 Address" under your active network adapter (usually Wi-Fi or Ethernet)

### macOS/Linux
```bash
ifconfig
# or
ip addr
```
Look for the "inet" address of your active network interface

## Update Configuration

Once you have your IP address, update these files:

### 1. Mobile App API Service
File: `mobile-app/services/api.ts`
```typescript
const API_BASE_URL = 'http://YOUR_IP_ADDRESS:8001/api';
```

### 2. Django Settings
File: `backend/backend/settings.py`
```python
ALLOWED_HOSTS = ['127.0.0.1', 'localhost', 'YOUR_IP_ADDRESS']

CORS_ALLOWED_ORIGINS = [
    "http://localhost:19006",
    "http://127.0.0.1:19006", 
    "exp://localhost:19000",
    "exp://127.0.0.1:19000",
    "exp://YOUR_IP_ADDRESS:19000",
    "http://YOUR_IP_ADDRESS:8081",
]
```

## Common Issues & Solutions

### "Failed to download remote update"
This usually means:
1. Your phone and computer are on different networks
2. Firewall is blocking the connection
3. Wrong IP address configured

### Solutions:
1. **Same Network**: Ensure phone and computer are on the same Wi-Fi
2. **Firewall**: Allow Python/Django through Windows Firewall
3. **Test Connection**: Open browser on phone: `http://YOUR_IP:8001/api/markets/`

### Windows Firewall Fix
1. Go to Windows Security → Firewall & network protection
2. Click "Allow an app through firewall"
3. Add Python and check both Private and Public networks

### Testing Connection
```bash
# Test from your computer
curl http://192.168.1.9:8001/api/markets/

# Should return JSON response with market data
```

## Current Configuration
- Backend: http://192.168.1.9:8001
- Frontend: exp://192.168.1.9:19000
- Web: http://192.168.1.9:8081

Replace `192.168.1.9` with your actual IP address.
