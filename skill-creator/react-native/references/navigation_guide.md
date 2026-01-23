# React Native Navigation Guide

## Navigation Setup

### 1. Installation

```bash
# Install navigation dependencies
npx expo install @react-navigation/native @react-navigation/stack @react-navigation/bottom-tabs @react-navigation/drawer
npx expo install react-native-screens react-native-safe-area-context
npx expo install react-native-gesture-handler react-native-reanimated
```

### 2. Basic Stack Navigation

```jsx
// App.js
import React from 'react';
import { NavigationContainer } from '@react-navigation/native';
import { createStackNavigator } from '@react-navigation/stack';

import HomeScreen from './screens/HomeScreen';
import DetailsScreen from './screens/DetailsScreen';
import ProfileScreen from './screens/ProfileScreen';

const Stack = createStackNavigator();

export default function App() {
  return (
    <NavigationContainer>
      <Stack.Navigator
        initialRouteName="Home"
        screenOptions={{
          headerStyle: {
            backgroundColor: '#007AFF',
          },
          headerTintColor: '#fff',
          headerTitleStyle: {
            fontWeight: 'bold',
          },
        }}
      >
        <Stack.Screen 
          name="Home" 
          component={HomeScreen}
          options={{ title: 'Home' }}
        />
        <Stack.Screen 
          name="Details" 
          component={DetailsScreen}
          options={{ title: 'Details' }}
        />
        <Stack.Screen 
          name="Profile" 
          component={ProfileScreen}
          options={{ title: 'Profile' }}
        />
      </Stack.Navigator>
    </NavigationContainer>
  );
}
```

### 3. Tab Navigation

```jsx
import React from 'react';
import { NavigationContainer } from '@react-navigation/native';
import { createBottomTabNavigator } from '@react-navigation/bottom-tabs';
import { createStackNavigator } from '@react-navigation/stack';

import HomeScreen from './screens/HomeScreen';
import DetailsScreen from './screens/DetailsScreen';
import ProfileScreen from './screens/ProfileScreen';
import SettingsScreen from './screens/SettingsScreen';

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

function ProfileStack() {
  return (
    <Stack.Navigator>
      <Stack.Screen name="Profile" component={ProfileScreen} />
      <Stack.Screen name="Settings" component={SettingsScreen} />
    </Stack.Navigator>
  );
}

export default function App() {
  return (
    <NavigationContainer>
      <Tab.Navigator
        screenOptions={({ route }) => ({
          tabBarIcon: ({ focused, color, size }) => {
            let iconName;
            
            if (route.name === 'Home') {
              iconName = focused ? 'home' : 'home-outline';
            } else if (route.name === 'Profile') {
              iconName = focused ? 'person' : 'person-outline';
            }
            
            return <Icon name={iconName} size={size} color={color} />;
          },
          tabBarActiveTintColor: '#007AFF',
          tabBarInactiveTintColor: 'gray',
          headerShown: false,
        })}
      >
        <Tab.Screen name="Home" component={HomeStack} />
        <Tab.Screen name="Profile" component={ProfileStack} />
      </Tab.Navigator>
    </NavigationContainer>
  );
}
```

### 4. Drawer Navigation

```jsx
import React from 'react';
import { NavigationContainer } from '@react-navigation/native';
import { createDrawerNavigator } from '@react-navigation/drawer';
import { createStackNavigator } from '@react-navigation/stack';

import HomeScreen from './screens/HomeScreen';
import DetailsScreen from './screens/DetailsScreen';
import ProfileScreen from './screens/ProfileScreen';
import CustomDrawerContent from './components/CustomDrawerContent';

const Drawer = createDrawerNavigator();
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
      <Drawer.Navigator
        drawerContent={(props) => <CustomDrawerContent {...props} />}
        screenOptions={{
          drawerStyle: {
            backgroundColor: '#fff',
            width: 240,
          },
          drawerActiveTintColor: '#007AFF',
          drawerInactiveTintColor: 'gray',
        }}
      >
        <Drawer.Screen name="Home" component={HomeStack} />
        <Drawer.Screen name="Profile" component={ProfileScreen} />
      </Drawer.Navigator>
    </NavigationContainer>
  );
}
```

## Navigation Patterns

### 1. Navigation with Parameters

```jsx
// Sending parameters
navigation.navigate('Details', {
  itemId: 86,
  title: 'My Item',
});

// Receiving parameters
const DetailsScreen = ({ route, navigation }) => {
  const { itemId, title } = route.params;

  return (
    <View>
      <Text>Details for: {title}</Text>
      <Text>Item ID: {itemId}</Text>
    </View>
  );
};
```

### 2. Custom Header Components

```jsx
<Stack.Screen
  name="Home"
  component={HomeScreen}
  options={{
    headerTitle: (props) => <CustomHeaderTitle {...props} />,
    headerRight: () => (
      <TouchableOpacity onPress={() => navigation.navigate('Settings')}>
        <Icon name="settings" size={24} color="#fff" />
      </TouchableOpacity>
    ),
  }}
/>
```

### 3. Deep Linking

```jsx
// App.js
export default function App() {
  const linking = {
    prefixes: ['myapp://', 'https://myapp.com'],
    config: {
      screens: {
        Home: 'home',
        Details: 'details/:id',
        Profile: 'profile/:userId',
      },
    },
  };

  return (
    <NavigationContainer linking={linking}>
      {/* Your navigators */}
    </NavigationContainer>
  );
}
```

### 4. Navigation Guards

```jsx
import { useFocusEffect } from '@react-navigation/native';

const ProtectedScreen = ({ navigation }) => {
  const [isAuthenticated, setIsAuthenticated] = useState(false);

  useFocusEffect(
    React.useCallback(() => {
      if (!isAuthenticated) {
        navigation.replace('Login');
      }
    }, [isAuthenticated, navigation])
  );

  if (!isAuthenticated) {
    return null;
  }

  return (
    <View>
      <Text>Protected Content</Text>
    </View>
  );
};
```

## Advanced Navigation

### 1. Nested Navigators

```jsx
// Main App with nested navigators
export default function App() {
  return (
    <NavigationContainer>
      <Tab.Navigator>
        <Tab.Screen name="Home" component={HomeTab} />
        <Tab.Screen name="Search" component={SearchTab} />
        <Tab.Screen name="Profile" component={ProfileTab} />
      </Tab.Navigator>
    </NavigationContainer>
  );
}

// Home Tab with Stack Navigator
function HomeTab() {
  return (
    <Stack.Navigator>
      <Stack.Screen name="HomeList" component={HomeListScreen} />
      <Stack.Screen name="ItemDetails" component={ItemDetailsScreen} />
    </Stack.Navigator>
  );
}
```

### 2. Custom Animations

```jsx
import { CardStyleInterpolators } from '@react-navigation/stack';

<Stack.Navigator
  screenOptions={{
    cardStyleInterpolator: CardStyleInterpolators.forHorizontalIOS,
    headerStyleInterpolator: HeaderStyleInterpolators.forFade,
  }}
>
  {/* Screens */}
</Stack.Navigator>
```

### 3. Navigation Events

```jsx
import { useFocusEffect } from '@react-navigation/native';

const MyScreen = () => {
  useFocusEffect(
    React.useCallback(() => {
      // Screen is focused
      console.log('Screen focused');
      
      return () => {
        // Screen is unfocused
        console.log('Screen unfocused');
      };
    }, [])
  );

  return <View>...</View>;
};
```

## Best Practices

1. **Keep navigation structure simple and intuitive**
2. **Use descriptive screen names**
3. **Implement proper deep linking**
4. **Handle loading states during navigation**
5. **Use navigation guards for protected routes**
6. **Test navigation flows thoroughly**
7. **Consider accessibility in navigation design**
