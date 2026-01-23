# 🔧 Connection Troubleshooting Guide

## Issue: "Failed to download remote update" in Expo Go

This error means your mobile app cannot connect to the backend server. Follow these steps:

## ✅ Quick Fixes

### 1. Check Backend Server Status
```bash
# In your backend directory
python manage.py runserver 0.0.0.0:8001
```
- Server should show: "Starting development server at http://0.0.0.0:8001/"
- **Important**: Use `0.0.0.0` not `127.0.0.1`

### 2. Verify Network Connection
```bash
# Test from your computer
curl http://192.168.1.9:8001/api/markets/
```
Should return JSON data.

### 3. Check Phone & Computer on Same Network
- Both devices must be connected to the same Wi-Fi
- Check IP addresses are in the same range (192.168.1.x)

### 4. Update IP Address in App
File: `mobile-app/services/api.ts`
```typescript
const API_BASE_URL = 'http://YOUR_ACTUAL_IP:8001/api';
```

## 🔍 Detailed Troubleshooting

### Step 1: Find Your IP Address
```cmd
ipconfig
```
Look for "IPv4 Address" under Wi-Fi adapter.

### Step 2: Test Backend Accessibility
Open browser on your computer: `http://YOUR_IP:8001/api/markets/`
- Should show market data in JSON format
- If not, backend server has issues

### Step 3: Test from Phone
Open browser on your phone: `http://YOUR_IP:8001/api/markets/`
- Should show same JSON data
- If not, network/firewall issue

### Step 4: Check Windows Firewall
1. Windows Security → Firewall & network protection
2. "Allow an app through firewall"
3. Add Python with both Private and Public networks checked

### Step 5: Restart Everything
1. Stop Django server (Ctrl+C)
2. Stop Expo server (Ctrl+C)
3. Restart both:
   ```bash
   # Backend
   python manage.py runserver 0.0.0.0:8001
   
   # Frontend (new terminal)
   npm start
   ```

## 🚨 Common Error Messages

### "Network request failed"
- Wrong IP address
- Backend not running
- Firewall blocking connection

### "Unable to connect to remote server"
- Phone and computer on different networks
- Backend server binding to wrong interface

### "CORS policy error"
- Backend CORS settings incorrect
- Missing IP in ALLOWED_HOSTS

## 📱 Testing the App

1. **Connection Status**: Look for green "Connected to Server" bar
2. **Market Loading**: Should show market list on first tab
3. **API Calls**: Check browser console for network errors

## 🛠️ Advanced Fixes

### Force Clear Expo Cache
```bash
expo start --clear
```

### Reset Network Settings on Phone
- Forget Wi-Fi network
- Reconnect to the same network
- Try the app again

### Check Router Settings
- Some routers block device-to-device communication
- Try different Wi-Fi network if available

## 📞 Current Configuration

- **Backend URL**: http://192.168.1.9:8001/api
- **Frontend URL**: exp://192.168.1.9:19000
- **Your IP**: 192.168.1.9

Replace `192.168.1.9` with your actual IP if different.

## ✅ Success Indicators

1. ✅ Backend shows "Starting development server at http://0.0.0.0:8001/"
2. ✅ Browser can access http://192.168.1.9:8001/api/markets/
3. ✅ Phone browser can access same URL
4. ✅ App shows green "Connected to Server" status
5. ✅ Market list loads in the app

If all these work, your connection is properly configured!
