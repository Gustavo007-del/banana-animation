#!/usr/bin/env python3
"""
Create Expo React Native app optimized for Django backend
"""

import os
import subprocess
import sys
from pathlib import Path

def run_command(cmd, cwd=None):
    """Run command and handle errors"""
    try:
        result = subprocess.run(cmd, shell=True, cwd=cwd, capture_output=True, text=True)
        if result.returncode != 0:
            print(f"Error running command: {cmd}")
            print(f"Error: {result.stderr}")
            return False
        return True
    except Exception as e:
        print(f"Exception running command: {cmd}")
        print(f"Error: {str(e)}")
        return False

def create_expo_app(app_name, backend_url="http://localhost:8000", base_dir="."):
    """Create Expo app with Django backend integration"""
    
    app_path = Path(base_dir) / app_name
    
    # Create Expo app
    if not run_command(f"npx create-expo-app {app_name} --template blank"):
        return False
    
    # Install additional dependencies
    deps = [
        "@react-navigation/native",
        "@react-navigation/stack", 
        "@react-navigation/bottom-tabs",
        "axios",
        "react-native-screens",
        "react-native-safe-area-context",
        "@react-native-async-storage/async-storage",
        "react-native-paper"
    ]
    
    for dep in deps:
        if not run_command(f"npm install {dep}", cwd=app_path):
            return False
    
    # Create API service
    api_service = f"""
import axios from 'axios';
import AsyncStorage from '@react-native-async-storage/async-storage';

const API_BASE_URL = '{backend_url}/api';

// Create axios instance
const api = axios.create({{
  baseURL: API_BASE_URL,
  headers: {{
    'Content-Type': 'application/json',
  }},
}});

// Request interceptor to add auth token
api.interceptors.request.use(
  async (config) => {{
    const token = await AsyncStorage.getItem('access_token');
    if (token) {{
      config.headers.Authorization = `Bearer ${{token}}`;
    }}
    return config;
  }},
  (error) => {{
    return Promise.reject(error);
  }}
);

// Response interceptor to handle token refresh
api.interceptors.response.use(
  (response) => response,
  async (error) => {{
    const originalRequest = error.config;
    
    if (error.response?.status === 401 && !originalRequest._retry) {{
      originalRequest._retry = true;
      
      try {{
        const refreshToken = await AsyncStorage.getItem('refresh_token');
        const response = await axios.post(`${{API_BASE_URL}}/auth/token/refresh/`, {{
          refresh: refreshToken,
        }});
        
        const {{ access }} = response.data;
        await AsyncStorage.setItem('access_token', access);
        
        // Retry the original request
        originalRequest.headers.Authorization = `Bearer ${{access}}`;
        return api(originalRequest);
      }} catch (refreshError) {{
        // Refresh failed, logout user
        await AsyncStorage.multiRemove(['access_token', 'refresh_token']);
        // Navigate to login screen (handled by AuthContext)
        return Promise.reject(refreshError);
      }}
    }}
    
    return Promise.reject(error);
  }}
);

// Auth API
export const authAPI = {{
  login: async (username, password) => {{
    try {{
      const response = await api.post('/users/login/', {{ username, password }});
      const {{ access, refresh, user }} = response.data;
      
      await AsyncStorage.multiSet([
        ['access_token', access],
        ['refresh_token', refresh],
        ['user_data', JSON.stringify(user)],
      ]);
      
      return {{ success: true, user }};
    }} catch (error) {{
      return {{ 
        success: false, 
        error: error.response?.data?.error || 'Login failed' 
      }};
    }}
  }},
  
  register: async (username, password, email) => {{
    try {{
      const response = await api.post('/users/register/', {{ 
        username, password, email 
      }});
      const {{ access, refresh, user }} = response.data;
      
      await AsyncStorage.multiSet([
        ['access_token', access],
        ['refresh_token', refresh],
        ['user_data', JSON.stringify(user)],
      ]);
      
      return {{ success: true, user }};
    }} catch (error) {{
      return {{ 
        success: false, 
        error: error.response?.data?.error || 'Registration failed' 
      }};
    }}
  }},
  
  logout: async () => {{
    await AsyncStorage.multiRemove(['access_token', 'refresh_token', 'user_data']);
  }},
  
  getCurrentUser: async () => {{
    try {{
      const userData = await AsyncStorage.getItem('user_data');
      return userData ? JSON.parse(userData) : null;
    }} catch (error) {{
      return null;
    }}
  }},
}};

// Generic API calls
export const apiCall = {{
  get: (url, config = {{}}) => api.get(url, config),
  post: (url, data = {{}}, config = {{}}) => api.post(url, data, config),
  put: (url, data = {{}}, config = {{}}) => api.put(url, data, config),
  delete: (url, config = {{}}) => api.delete(url, config),
}};

export default api;
"""
    
    with open(app_path / "services" / "api.js", "w") as f:
        f.write(api_service)
    
    # Create Auth Context
    auth_context = f"""
import React, {{ createContext, useContext, useReducer, useEffect }} from 'react';
import {{ authAPI }} from '../services/api';

const AuthContext = createContext();

const authReducer = (state, action) => {{
  switch (action.type) {{
    case 'LOGIN_SUCCESS':
      return {{
        ...state,
        isAuthenticated: true,
        user: action.payload.user,
        loading: false,
        error: null,
      }};
    case 'LOGIN_FAILURE':
      return {{
        ...state,
        isAuthenticated: false,
        user: null,
        loading: false,
        error: action.payload.error,
      }};
    case 'LOGOUT':
      return {{
        ...state,
        isAuthenticated: false,
        user: null,
        loading: false,
        error: null,
      }};
    case 'SET_LOADING':
      return {{
        ...state,
        loading: action.payload,
      }};
    default:
      return state;
  }}
}};

const initialState = {{
  isAuthenticated: false,
  user: null,
  loading: true,
  error: null,
}};

export const AuthProvider = ({{ children }}) => {{
  const [state, dispatch] = useReducer(authReducer, initialState);
  
  useEffect(() => {{
    checkAuthStatus();
  }}, []);
  
  const checkAuthStatus = async () => {{
    try {{
      const user = await authAPI.getCurrentUser();
      if (user) {{
        dispatch({{
          type: 'LOGIN_SUCCESS',
          payload: {{ user }},
        }});
      }} else {{
        dispatch({{ type: 'SET_LOADING', payload: false }});
      }}
    }} catch (error) {{
      dispatch({{ type: 'SET_LOADING', payload: false }});
    }}
  }};
  
  const login = async (username, password) => {{
    dispatch({{ type: 'SET_LOADING', payload: true }});
    
    try {{
      const result = await authAPI.login(username, password);
      if (result.success) {{
        dispatch({{
          type: 'LOGIN_SUCCESS',
          payload: {{ user: result.user }},
        }});
      }} else {{
        dispatch({{
          type: 'LOGIN_FAILURE',
          payload: {{ error: result.error }},
        }});
      }}
    }} catch (error) {{
      dispatch({{
        type: 'LOGIN_FAILURE',
        payload: {{ error: 'Login failed' }},
      }});
    }}
  }};
  
  const register = async (username, password, email) => {{
    dispatch({{ type: 'SET_LOADING', payload: true }});
    
    try {{
      const result = await authAPI.register(username, password, email);
      if (result.success) {{
        dispatch({{
          type: 'LOGIN_SUCCESS',
          payload: {{ user: result.user }},
        }});
      }} else {{
        dispatch({{
          type: 'LOGIN_FAILURE',
          payload: {{ error: result.error }},
        }});
      }}
    }} catch (error) {{
      dispatch({{
        type: 'LOGIN_FAILURE',
        payload: {{ error: 'Registration failed' }},
      }});
    }}
  }};
  
  const logout = async () => {{
    await authAPI.logout();
    dispatch({{ type: 'LOGOUT' }});
  }};
  
  return (
    <AuthContext.Provider
      value={{{{
        ...state,
        login,
        register,
        logout,
      }}}}
    >
      {{children}}
    </AuthContext.Provider>
  );
}};

export const useAuth = () => {{
  const context = useContext(AuthContext);
  if (!context) {{
    throw new Error('useAuth must be used within an AuthProvider');
  }}
  return context;
}};
"""
    
    with open(app_path / "contexts" / "AuthContext.js", "w") as f:
        f.write(auth_context)
    
    # Create navigation structure
    navigation = f"""
import React from 'react';
import {{ NavigationContainer }} from '@react-navigation/native';
import {{ createNativeStackNavigator }} from '@react-navigation/native-stack';
import {{ createBottomTabNavigator }} from '@react-navigation/bottom-tabs';
import {{ useAuth }} from '../contexts/AuthContext';

// Import screens (create these separately)
// import LoginScreen from '../screens/LoginScreen';
// import RegisterScreen from '../screens/RegisterScreen';
// import HomeScreen from '../screens/HomeScreen';
// import ProfileScreen from '../screens/ProfileScreen';

const Stack = createNativeStackNavigator();
const Tab = createBottomTabNavigator();

const AuthStack = () => (
  <Stack.Navigator>
    <Stack.Screen 
      name="Login" 
      component={{LoginScreen}} 
      options={{ headerShown: false }}
    />
    <Stack.Screen 
      name="Register" 
      component={{RegisterScreen}} 
      options={{ headerShown: false }}
    />
  </Stack.Navigator>
);

const MainTabs = () => (
  <Tab.Navigator>
    <Tab.Screen 
      name="Home" 
      component={{HomeScreen}}
      options={{ title: 'Home' }}
    />
    <Tab.Screen 
      name="Profile" 
      component={{ProfileScreen}}
      options={{ title: 'Profile' }}
    />
  </Tab.Navigator>
);

const AppNavigator = () => {{
  const {{ isAuthenticated, loading }} = useAuth();
  
  if (loading) {{
    // You can show a loading screen here
    return null;
  }}
  
  return (
    <NavigationContainer>
      {{isAuthenticated ? <MainTabs /> : <AuthStack />}}
    </NavigationContainer>
  );
}};

export default AppNavigator;
"""
    
    with open(app_path / "navigation" / "AppNavigator.js", "w") as f:
        f.write(navigation)
    
    # Create example screens
    login_screen = f"""
import React, {{ useState }} from 'react';
import {{
  View,
  Text,
  TextInput,
  TouchableOpacity,
  StyleSheet,
  Alert,
}} from 'react-native';
import {{ useAuth }} from '../contexts/AuthContext';

const LoginScreen = ({{ navigation }}) => {{
  const [username, setUsername] = useState('');
  const [password, setPassword] = useState('');
  const {{ login, loading, error }} = useAuth();
  
  const handleLogin = async () => {{
    if (!username || !password) {{
      Alert.alert('Error', 'Please fill in all fields');
      return;
    }}
    
    await login(username, password);
  }};
  
  return (
    <View style={styles.container}>
      <Text style={styles.title}}>Login</Text>
      
      <TextInput
        style={styles.input}}
        placeholder="Username"
        value={{username}}
        onChangeText={{setUsername}}
        autoCapitalize="none"
      />
      
      <TextInput
        style={styles.input}}
        placeholder="Password"
        value={{password}}
        onChangeText={{setPassword}}
        secureTextEntry
      />
      
      {{error && <Text style={styles.errorText}}>{{error}}</Text>}}
      
      <TouchableOpacity 
        style={[styles.button, loading && styles.buttonDisabled]}}
        onPress={{handleLogin}}
        disabled={{loading}}
      >
        <Text style={styles.buttonText}}>
          {{loading ? 'Logging in...' : 'Login'}}
        </Text>
      </TouchableOpacity>
      
      <TouchableOpacity 
        style={styles.linkButton}}
        onPress={{() => navigation.navigate('Register')}}
      >
        <Text style={styles.linkText}}>
          Don't have an account? Register
        </Text>
      </TouchableOpacity>
    </View>
  );
}};

const styles = StyleSheet.create({{
  container: {{
    flex: 1,
    justifyContent: 'center',
    padding: 20,
    backgroundColor: '#f5f5f5',
  }},
  title: {{
    fontSize: 24,
    fontWeight: 'bold',
    textAlign: 'center',
    marginBottom: 30,
    color: '#333',
  }},
  input: {{
    height: 50,
    borderColor: '#ddd',
    borderWidth: 1,
    borderRadius: 8,
    paddingHorizontal: 15,
    marginBottom: 15,
    backgroundColor: '#fff',
  }},
  button: {{
    backgroundColor: '#007AFF',
    padding: 15,
    borderRadius: 8,
    alignItems: 'center',
  }},
  buttonDisabled: {{
    backgroundColor: '#ccc',
  }},
  buttonText: {{
    color: '#fff',
    fontSize: 16,
    fontWeight: 'bold',
  }},
  linkButton: {{
    marginTop: 20,
    alignItems: 'center',
  }},
  linkText: {{
    color: '#007AFF',
    fontSize: 14,
  }},
  errorText: {{
    color: 'red',
    textAlign: 'center',
    marginBottom: 10,
  }},
}});

export default LoginScreen;
"""
    
    with open(app_path / "screens" / "LoginScreen.js", "w") as f:
        f.write(login_screen)
    
    print(f"Expo app '{app_name}' created successfully!")
    print(f"Backend URL configured: {backend_url}")
    print(f"Next steps:")
    print(f"1. cd {app_name}")
    print(f"2. npm start")
    print(f"3. Open Expo Go app and scan QR code")
    print(f"4. Update the placeholder screen imports in navigation")
    
    return True

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python create_expo_app.py <app_name> [backend_url]")
        print("Example: python create_expo_app.py MyMobileApp http://localhost:8000")
        sys.exit(1)
    
    app_name = sys.argv[1]
    backend_url = sys.argv[2] if len(sys.argv) > 2 else "http://localhost:8000"
    create_expo_app(app_name, backend_url)
