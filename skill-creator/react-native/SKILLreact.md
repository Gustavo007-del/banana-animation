---
name: react-native
description: Comprehensive React Native development skill covering project setup, Expo Go development, Expo CLI workflows, component patterns, navigation, state management, platform-specific features, debugging, and production deployment. Use when Claude needs to work with React Native applications for creating new React Native or Expo projects, setting up development environments and workflows, implementing common UI patterns and navigation, integrating device APIs and platform-specific features, debugging and troubleshooting React Native issues, and building and deploying to app stores.
---

# React Native

## Overview

Enables complete React Native application development with Expo CLI and Expo Go workflows, from project initialization to production deployment.

## Quick Start

### Choose Your Setup

**Expo (Recommended for beginners):**
```bash
npx create-expo-app my-app
cd my-app
npx expo start
```

**Bare React Native:**
```bash
npx react-native init MyApp
cd MyApp
npx react-native run-android  # or run-ios
```

### Development Workflow

1. **Start development server**: `npx expo start`
2. **Test on device**: Scan QR code with Expo Go app
3. **Hot reload**: Changes appear automatically
4. **Debug**: Shake device to open developer menu

## Project Setup

### New Expo Project

```bash
# Basic project
npx create-expo-app my-app

# With template
npx create-expo-app my-app -t tabs
npx create-expo-app my-app -t navigation
npx create-expo-app my-app -t bare-workflow
```

### Essential Dependencies

```bash
# Navigation
npx expo install @react-navigation/native @react-navigation/stack @react-navigation/bottom-tabs
npx expo install react-native-screens react-native-safe-area-context

# State Management
npm install @reduxjs/toolkit react-redux
# or
npm install zustand

# UI Components
npx expo install react-native-paper
npx expo install react-native-vector-icons

# Device APIs
npx expo install expo-camera expo-location expo-notifications
```

## Core Patterns

### Component Structure

```jsx
import React, { useState, useEffect } from 'react';
import { View, Text, StyleSheet, TouchableOpacity } from 'react-native';
import { SafeAreaView } from 'react-native-safe-area-context';

const MyComponent = ({ navigation, route }) => {
  const [data, setData] = useState(null);

  useEffect(() => {
    // Component lifecycle
  }, []);

  return (
    <SafeAreaView style={styles.container}>
      <View style={styles.content}>
        <Text style={styles.title}>My Component</Text>
        <TouchableOpacity 
          style={styles.button}
          onPress={() => navigation.navigate('Details')}
        >
          <Text style={styles.buttonText}>Go to Details</Text>
        </TouchableOpacity>
      </View>
    </SafeAreaView>
  );
};

const styles = StyleSheet.create({
  container: {
    flex: 1,
    backgroundColor: '#fff',
  },
  content: {
    flex: 1,
    padding: 20,
    justifyContent: 'center',
  },
  title: {
    fontSize: 24,
    fontWeight: 'bold',
    marginBottom: 20,
  },
  button: {
    backgroundColor: '#007AFF',
    padding: 15,
    borderRadius: 8,
    alignItems: 'center',
  },
  buttonText: {
    color: '#fff',
    fontSize: 16,
    fontWeight: '600',
  },
});

export default MyComponent;
```

### Navigation Setup

```jsx
// App.js
import React from 'react';
import { NavigationContainer } from '@react-navigation/native';
import { createBottomTabNavigator } from '@react-navigation/bottom-tabs';
import { createStackNavigator } from '@react-navigation/stack';

import HomeScreen from './screens/HomeScreen';
import DetailsScreen from './screens/DetailsScreen';
import ProfileScreen from './screens/ProfileScreen';

const Tab = createBottomTabNavigator();
const Stack = createStackNavigator();

function HomeStack() {
  return (
    <Stack.Navigator>
      <Stack.Screen name="Home" component={HomeScreen} />
      <Stack.Screen name="Details" component={DetailsScreen} />
    </Stack.Navigator>
  );
}

export default function App() {
  return (
    <NavigationContainer>
      <Tab.Navigator>
        <Tab.Screen name="Home" component={HomeStack} />
        <Tab.Screen name="Profile" component={ProfileScreen} />
      </Tab.Navigator>
    </NavigationContainer>
  );
}
```

## State Management

### Zustand (Simple)

```jsx
// store/useStore.js
import { create } from 'zustand';

const useStore = create((set) => ({
  user: null,
  setUser: (user) => set({ user }),
  posts: [],
  fetchPosts: async () => {
    const response = await fetch('/api/posts');
    const posts = await response.json();
    set({ posts });
  },
}));

export default useStore;

// Component usage
import useStore from '../store/useStore';

const ProfileScreen = () => {
  const user = useStore((state) => state.user);
  const setUser = useStore((state) => state.setUser);
  
  return (
    <View>
      <Text>Welcome {user?.name}</Text>
    </View>
  );
};
```

### Redux Toolkit (Complex)

```jsx
// store/store.js
import { configureStore } from '@reduxjs/toolkit';
import userSlice from './userSlice';
import postsSlice from './postsSlice';

export const store = configureStore({
  reducer: {
    user: userSlice,
    posts: postsSlice,
  },
});

// slices/userSlice.js
import { createSlice } from '@reduxjs/toolkit';

const userSlice = createSlice({
  name: 'user',
  initialState: { user: null, loading: false },
  reducers: {
    setUser: (state, action) => {
      state.user = action.payload;
    },
    setLoading: (state, action) => {
      state.loading = action.payload;
    },
  },
});

export const { setUser, setLoading } = userSlice.actions;
export default userSlice.reducer;
```

## Device APIs

### Camera

```jsx
import React, { useState, useEffect } from 'react';
import { View, TouchableOpacity, Text, Image } from 'react-native';
import { Camera } from 'expo-camera';

const CameraComponent = () => {
  const [hasPermission, setHasPermission] = useState(null);
  const [camera, setCamera] = useState(null);

  useEffect(() => {
    (async () => {
      const { status } = await Camera.requestCameraPermissionsAsync();
      setHasPermission(status === 'granted');
    })();
  }, []);

  const takePicture = async () => {
    if (camera) {
      const photo = await camera.takePictureAsync();
      console.log(photo);
    }
  };

  if (hasPermission === null) {
    return <View />;
  }
  if (hasPermission === false) {
    return <Text>No access to camera</Text>;
  }

  return (
    <View style={{ flex: 1 }}>
      <Camera 
        style={{ flex: 1 }} 
        type={Camera.Constants.Type.back}
        ref={ref => setCamera(ref)}
      />
      <TouchableOpacity 
        style={{ 
          position: 'absolute', 
          bottom: 50, 
          alignSelf: 'center',
          backgroundColor: '#fff',
          padding: 20,
          borderRadius: 50
        }}
        onPress={takePicture}
      >
        <Text>Take Photo</Text>
      </TouchableOpacity>
    </View>
  );
};
```

### Location

```jsx
import React, { useState, useEffect } from 'react';
import { View, Text } from 'react-native';
import * as Location from 'expo-location';

const LocationComponent = () => {
  const [location, setLocation] = useState(null);
  const [errorMsg, setErrorMsg] = useState(null);

  useEffect(() => {
    (async () => {
      let { status } = await Location.requestForegroundPermissionsAsync();
      if (status !== 'granted') {
        setErrorMsg('Permission to access location was denied');
        return;
      }

      let location = await Location.getCurrentPositionAsync({});
      setLocation(location);
    })();
  }, []);

  let text = 'Waiting..';
  if (errorMsg) {
    text = errorMsg;
  } else if (location) {
    text = JSON.stringify(location);
  }

  return (
    <View>
      <Text>{text}</Text>
    </View>
  );
};
```

## Styling Patterns

### Theme System

```jsx
// theme/theme.js
export const colors = {
  primary: '#007AFF',
  secondary: '#5856D6',
  success: '#34C759',
  warning: '#FF9500',
  error: '#FF3B30',
  background: '#FFFFFF',
  surface: '#F2F2F7',
  text: '#000000',
  textSecondary: '#8E8E93',
};

export const typography = {
  h1: {
    fontSize: 32,
    fontWeight: 'bold',
    lineHeight: 40,
  },
  h2: {
    fontSize: 24,
    fontWeight: 'bold',
    lineHeight: 32,
  },
  body: {
    fontSize: 16,
    lineHeight: 24,
  },
  caption: {
    fontSize: 12,
    lineHeight: 16,
  },
};

export const spacing = {
  xs: 4,
  sm: 8,
  md: 16,
  lg: 24,
  xl: 32,
};

// Component usage
import { colors, typography, spacing } from '../theme/theme';

const styles = StyleSheet.create({
  container: {
    flex: 1,
    backgroundColor: colors.background,
    padding: spacing.md,
  },
  title: {
    ...typography.h1,
    color: colors.text,
    marginBottom: spacing.md,
  },
});
```

## Debugging

### Common Issues

**Metro bundler issues:**
```bash
npx expo start --clear
npx expo start --reset-cache
```

**Font loading issues:**
```bash
npx expo install expo-font
```

**Navigation issues:**
- Ensure all screens are properly exported
- Check navigation container wrapping
- Verify screen names match

### Debug Tools

1. **Flipper**: Advanced debugging tool
2. **React Native Debugger**: Chrome DevTools integration
3. **Expo Dev Tools**: Built-in debugging interface
4. **Console logs**: `console.log()` and `console.warn()`

## Building & Deployment

### Expo Build

```bash
# Build for app stores
npx expo build:android
npx expo build:ios

# Build with EAS (recommended)
npx eas build --platform android
npx eas build --platform ios

# Preview build
npx eas build --platform android --profile preview
```

### App.json Configuration

```json
{
  "expo": {
    "name": "My App",
    "slug": "my-app",
    "version": "1.0.0",
    "orientation": "portrait",
    "icon": "./assets/icon.png",
    "userInterfaceStyle": "light",
    "splash": {
      "image": "./assets/splash.png",
      "resizeMode": "contain",
      "backgroundColor": "#ffffff"
    },
    "assetBundlePatterns": [
      "**/*"
    ],
    "ios": {
      "supportsTablet": true,
      "bundleIdentifier": "com.company.myapp"
    },
    "android": {
      "adaptiveIcon": {
        "foregroundImage": "./assets/adaptive-icon.png",
        "backgroundColor": "#FFFFFF"
      },
      "package": "com.company.myapp"
    },
    "web": {
      "favicon": "./assets/favicon.png"
    }
  }
}
```

## Resources

### scripts/
- `setup_project.py` - Automated project setup with dependencies
- `build_and_deploy.py` - Build and deployment automation
- `device_testing.py` - Device testing utilities

### references/
- `component_patterns.md` - Common React Native component patterns
- `navigation_guide.md` - Comprehensive navigation setup guide
- `api_integration.md` - REST API and GraphQL integration patterns
- `performance_tips.md` - Performance optimization techniques

### assets/
- `project-templates/` - Starter project templates
- `component-templates/` - Reusable component boilerplates
- `icons/` - Common app icons and assets