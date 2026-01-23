#!/usr/bin/env python3
"""
React Native Project Setup Script

Automates the setup of React Native/Expo projects with common dependencies
and configurations for different project types.

Usage:
    python setup_project.py <project-name> [template] [options]

Templates:
    - basic: Basic Expo project
    - tabs: Tab navigation project
    - navigation: Stack navigation project
    - fullstack: Full-featured app with state management
"""

import os
import sys
import subprocess
import json
from pathlib import Path

def run_command(cmd, cwd=None):
    """Run a shell command and return the result."""
    try:
        result = subprocess.run(cmd, shell=True, cwd=cwd, capture_output=True, text=True)
        if result.returncode != 0:
            print(f"Error running command: {cmd}")
            print(f"Error: {result.stderr}")
            return False
        return True
    except Exception as e:
        print(f"Exception running command: {cmd}")
        print(f"Error: {e}")
        return False

def create_expo_project(project_name, template="basic"):
    """Create a new Expo project."""
    print(f"🚀 Creating Expo project: {project_name}")
    
    # Create the project
    template_map = {
        "basic": "",
        "tabs": "-t tabs",
        "navigation": "-t navigation",
        "bare-workflow": "-t bare-workflow"
    }
    
    template_flag = template_map.get(template, "")
    cmd = f"npx create-expo-app {project_name} {template_flag}"
    
    if not run_command(cmd):
        return False
    
    print(f"✅ Created project: {project_name}")
    return True

def install_dependencies(project_path, dependencies):
    """Install npm dependencies."""
    print("📦 Installing dependencies...")
    
    for dep in dependencies:
        if isinstance(dep, dict):
            # Handle expo install vs npm install
            if dep.get("expo"):
                cmd = f"cd {project_path} && npx expo install {' '.join(dep['packages'])}"
            else:
                cmd = f"cd {project_path} && npm install {' '.join(dep['packages'])}"
        else:
            cmd = f"cd {project_path} && npm install {dep}"
        
        if not run_command(cmd):
            print(f"❌ Failed to install: {dep}")
            return False
    
    print("✅ Dependencies installed")
    return True

def setup_project_structure(project_path):
    """Create common project structure."""
    print("📁 Setting up project structure...")
    
    directories = [
        "src",
        "src/components",
        "src/screens",
        "src/navigation",
        "src/services",
        "src/store",
        "src/theme",
        "src/utils",
        "src/hooks",
        "assets",
        "assets/images",
        "assets/icons",
        "assets/fonts"
    ]
    
    for directory in directories:
        dir_path = Path(project_path) / directory
        dir_path.mkdir(parents=True, exist_ok=True)
    
    print("✅ Project structure created")

def create_theme_files(project_path):
    """Create theme files."""
    print("🎨 Creating theme files...")
    
    theme_content = '''export const colors = {
  primary: '#007AFF',
  secondary: '#5856D6',
  success: '#34C759',
  warning: '#FF9500',
  error: '#FF3B30',
  background: '#FFFFFF',
  surface: '#F2F2F7',
  text: '#000000',
  textSecondary: '#8E8E93',
  border: '#C6C6C8',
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
  h3: {
    fontSize: 20,
    fontWeight: '600',
    lineHeight: 28,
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
  xxl: 48,
};

export const borderRadius = {
  sm: 4,
  md: 8,
  lg: 12,
  xl: 16,
};
'''
    
    theme_file = Path(project_path) / "src" / "theme" / "theme.js"
    theme_file.write_text(theme_content)
    
    print("✅ Theme files created")

def create_navigation_files(project_path, template):
    """Create navigation files."""
    print("🧭 Creating navigation files...")
    
    if template in ["tabs", "navigation"]:
        navigation_content = '''import React from 'react';
import { NavigationContainer } from '@react-navigation/native';
import { createBottomTabNavigator } from '@react-navigation/bottom-tabs';
import { createStackNavigator } from '@react-navigation/stack';

import HomeScreen from '../screens/HomeScreen';
import DetailsScreen from '../screens/DetailsScreen';
import ProfileScreen from '../screens/ProfileScreen';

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

export default function AppNavigator() {
  return (
    <NavigationContainer>
      <Tab.Navigator>
        <Tab.Screen name="Home" component={HomeStack} />
        <Tab.Screen name="Profile" component={ProfileScreen} />
      </Tab.Navigator>
    </NavigationContainer>
  );
}
'''
        
        nav_file = Path(project_path) / "src" / "navigation" / "AppNavigator.js"
        nav_file.write_text(navigation_content)
    
    print("✅ Navigation files created")

def create_example_screens(project_path):
    """Create example screens."""
    print("📱 Creating example screens...")
    
    home_screen_content = '''import React from 'react';
import { View, Text, StyleSheet, TouchableOpacity } from 'react-native';
import { SafeAreaView } from 'react-native-safe-area-context';

const HomeScreen = ({ navigation }) => {
  return (
    <SafeAreaView style={styles.container}>
      <View style={styles.content}>
        <Text style={styles.title}>Welcome to React Native!</Text>
        <Text style={styles.subtitle}>Your app is ready to go</Text>
        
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
    alignItems: 'center',
  },
  title: {
    fontSize: 24,
    fontWeight: 'bold',
    marginBottom: 8,
  },
  subtitle: {
    fontSize: 16,
    color: '#666',
    marginBottom: 32,
  },
  button: {
    backgroundColor: '#007AFF',
    paddingHorizontal: 24,
    paddingVertical: 12,
    borderRadius: 8,
  },
  buttonText: {
    color: '#fff',
    fontSize: 16,
    fontWeight: '600',
  },
});

export default HomeScreen;
'''
    
    details_screen_content = '''import React from 'react';
import { View, Text, StyleSheet } from 'react-native';
import { SafeAreaView } from 'react-native-safe-area-context';

const DetailsScreen = ({ route }) => {
  return (
    <SafeAreaView style={styles.container}>
      <View style={styles.content}>
        <Text style={styles.title}>Details Screen</Text>
        <Text style={styles.description}>This is a details screen example.</Text>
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
  },
  title: {
    fontSize: 24,
    fontWeight: 'bold',
    marginBottom: 16,
  },
  description: {
    fontSize: 16,
    lineHeight: 24,
  },
});

export default DetailsScreen;
'''
    
    profile_screen_content = '''import React from 'react';
import { View, Text, StyleSheet } from 'react-native';
import { SafeAreaView } from 'react-native-safe-area-context';

const ProfileScreen = () => {
  return (
    <SafeAreaView style={styles.container}>
      <View style={styles.content}>
        <Text style={styles.title}>Profile</Text>
        <Text style={styles.description}>User profile screen</Text>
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
  },
  title: {
    fontSize: 24,
    fontWeight: 'bold',
    marginBottom: 16,
  },
  description: {
    fontSize: 16,
    lineHeight: 24,
  },
});

export default ProfileScreen;
'''
    
    screens_dir = Path(project_path) / "src" / "screens"
    (screens_dir / "HomeScreen.js").write_text(home_screen_content)
    (screens_dir / "DetailsScreen.js").write_text(details_screen_content)
    (screens_dir / "ProfileScreen.js").write_text(profile_screen_content)
    
    print("✅ Example screens created")

def setup_project(project_name, template="basic"):
    """Main setup function."""
    print(f"🚀 Setting up React Native project: {project_name}")
    
    # Create project
    if not create_expo_project(project_name, template):
        return False
    
    project_path = Path.cwd() / project_name
    
    # Setup project structure
    setup_project_structure(project_path)
    
    # Install dependencies based on template
    dependencies = get_dependencies_for_template(template)
    if not install_dependencies(project_path, dependencies):
        return False
    
    # Create theme files
    create_theme_files(project_path)
    
    # Create navigation files
    create_navigation_files(project_path, template)
    
    # Create example screens
    create_example_screens(project_path)
    
    print(f"\n✅ Project setup complete!")
    print(f"📁 Location: {project_path}")
    print(f"\nNext steps:")
    print(f"1. cd {project_name}")
    print(f"2. npx expo start")
    print(f"3. Scan QR code with Expo Go app")
    
    return True

def get_dependencies_for_template(template):
    """Get dependencies for each template."""
    
    base_deps = [
        {"expo": ["react-native-screens", "react-native-safe-area-context"]}
    ]
    
    if template in ["tabs", "navigation"]:
        base_deps.extend([
            {"expo": ["@react-navigation/native", "@react-navigation/stack", "@react-navigation/bottom-tabs"]}
        ])
    
    if template == "fullstack":
        base_deps.extend([
            {"expo": ["@react-navigation/native", "@react-navigation/stack", "@react-navigation/bottom-tabs"]},
            {"packages": ["zustand"]},
            {"expo": ["react-native-paper", "react-native-vector-icons"]},
            {"expo": ["expo-camera", "expo-location", "expo-notifications"]}
        ])
    
    return base_deps

def main():
    if len(sys.argv) < 2:
        print("Usage: python setup_project.py <project-name> [template]")
        print("\nTemplates:")
        print("  basic       - Basic Expo project")
        print("  tabs        - Tab navigation project")
        print("  navigation  - Stack navigation project")
        print("  fullstack   - Full-featured app with state management")
        sys.exit(1)
    
    project_name = sys.argv[1]
    template = sys.argv[2] if len(sys.argv) > 2 else "basic"
    
    if template not in ["basic", "tabs", "navigation", "fullstack"]:
        print(f"❌ Unknown template: {template}")
        sys.exit(1)
    
    if setup_project(project_name, template):
        sys.exit(0)
    else:
        sys.exit(1)

if __name__ == "__main__":
    main()
