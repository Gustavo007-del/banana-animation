#!/usr/bin/env python3
"""
React Native Build and Deploy Script

Automates the build and deployment process for React Native/Expo apps
to various platforms and app stores.

Usage:
    python build_and_deploy.py <project-path> [platform] [environment]

Platforms:
    - android: Build for Android
    - ios: Build for iOS
    - all: Build for both platforms

Environments:
    - development: Development build
    - staging: Staging build
    - production: Production build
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

def check_eas_cli():
    """Check if EAS CLI is installed."""
    try:
        result = subprocess.run("eas --version", shell=True, capture_output=True, text=True)
        return result.returncode == 0
    except:
        return False

def install_eas_cli():
    """Install EAS CLI if not present."""
    if not check_eas_cli():
        print("📦 Installing EAS CLI...")
        if not run_command("npm install -g eas-cli"):
            print("❌ Failed to install EAS CLI")
            return False
        print("✅ EAS CLI installed")
    return True

def validate_project(project_path):
    """Validate the project structure and configuration."""
    print("🔍 Validating project...")
    
    project_path = Path(project_path)
    
    # Check if project exists
    if not project_path.exists():
        print(f"❌ Project path does not exist: {project_path}")
        return False
    
    # Check for app.json
    app_json = project_path / "app.json"
    if not app_json.exists():
        print("❌ app.json not found")
        return False
    
    # Check for package.json
    package_json = project_path / "package.json"
    if not package_json.exists():
        print("❌ package.json not found")
        return False
    
    print("✅ Project validation passed")
    return True

def update_app_version(project_path, environment):
    """Update app version based on environment."""
    print(f"📝 Updating app version for {environment}...")
    
    app_json_path = Path(project_path) / "app.json"
    
    try:
        with open(app_json_path, 'r') as f:
            app_config = json.load(f)
        
        # Update version based on environment
        if environment == "production":
            # Increment version for production
            current_version = app_config["expo"]["version"]
            parts = current_version.split(".")
            if len(parts) == 3:
                parts[2] = str(int(parts[2]) + 1)
                app_config["expo"]["version"] = ".".join(parts)
        
        # Add environment-specific configuration
        if environment == "staging":
            app_config["expo"]["name"] = f"{app_config['expo']['name']} (Staging)"
            app_config["expo"]["slug"] = f"{app_config['expo']['slug']}-staging"
        
        with open(app_json_path, 'w') as f:
            json.dump(app_config, f, indent=2)
        
        print(f"✅ App version updated: {app_config['expo']['version']}")
        return True
        
    except Exception as e:
        print(f"❌ Failed to update app version: {e}")
        return False

def build_for_platform(project_path, platform, environment):
    """Build the app for a specific platform."""
    print(f"🔨 Building for {platform} ({environment})...")
    
    build_profiles = {
        "development": "development",
        "staging": "preview", 
        "production": "production"
    }
    
    profile = build_profiles.get(environment, "development")
    
    # Use EAS build
    cmd = f"eas build --platform {platform} --profile {profile}"
    
    if environment == "development":
        cmd += " --local"
    
    if not run_command(cmd, cwd=project_path):
        print(f"❌ Build failed for {platform}")
        return False
    
    print(f"✅ Build completed for {platform}")
    return True

def submit_to_store(project_path, platform, environment):
    """Submit build to app store."""
    if environment != "production":
        print("⏭️ Skipping store submission (not production)")
        return True
    
    print(f"📤 Submitting to {platform} store...")
    
    cmd = f"eas submit --platform {platform}"
    
    if not run_command(cmd, cwd=project_path):
        print(f"❌ Store submission failed for {platform}")
        return False
    
    print(f"✅ Submitted to {platform} store")
    return True

def create_build_artifacts(project_path):
    """Create build artifacts and documentation."""
    print("📦 Creating build artifacts...")
    
    artifacts_dir = Path(project_path) / "build-artifacts"
    artifacts_dir.mkdir(exist_ok=True)
    
    # Copy app.json
    import shutil
    shutil.copy2(Path(project_path) / "app.json", artifacts_dir / "app.json")
    
    # Create build info
    build_info = {
        "timestamp": str(Path().cwd()),
        "node_version": sys.version,
        "platform": sys.platform
    }
    
    with open(artifacts_dir / "build-info.json", 'w') as f:
        json.dump(build_info, f, indent=2)
    
    print("✅ Build artifacts created")

def build_and_deploy(project_path, platform="all", environment="development"):
    """Main build and deploy function."""
    print(f"🚀 Starting build and deploy process...")
    print(f"Project: {project_path}")
    print(f"Platform: {platform}")
    print(f"Environment: {environment}")
    print()
    
    # Validate project
    if not validate_project(project_path):
        return False
    
    # Install EAS CLI
    if not install_eas_cli():
        return False
    
    # Update app version
    if not update_app_version(project_path, environment):
        return False
    
    # Build for specified platforms
    platforms = ["android", "ios"] if platform == "all" else [platform]
    
    for plat in platforms:
        if not build_for_platform(project_path, plat, environment):
            return False
        
        # Submit to store for production builds
        if environment == "production":
            if not submit_to_store(project_path, plat, environment):
                return False
    
    # Create build artifacts
    create_build_artifacts(project_path)
    
    print(f"\n✅ Build and deploy completed successfully!")
    print(f"📁 Build artifacts: {Path(project_path) / 'build-artifacts'}")
    
    return True

def show_help():
    """Show help information."""
    print("React Native Build and Deploy Script")
    print()
    print("Usage:")
    print("  python build_and_deploy.py <project-path> [platform] [environment]")
    print()
    print("Platforms:")
    print("  android    - Build for Android")
    print("  ios        - Build for iOS")
    print("  all        - Build for both platforms (default)")
    print()
    print("Environments:")
    print("  development - Development build (default)")
    print("  staging     - Staging build")
    print("  production  - Production build")
    print()
    print("Examples:")
    print("  python build_and_deploy.py ./my-app")
    print("  python build_and_deploy.py ./my-app android production")
    print("  python build_and_deploy.py ./my-app all staging")

def main():
    if len(sys.argv) < 2 or sys.argv[1] in ["-h", "--help"]:
        show_help()
        sys.exit(0 if sys.argv[1] in ["-h", "--help"] else 1)
    
    project_path = sys.argv[1]
    platform = sys.argv[2] if len(sys.argv) > 2 else "all"
    environment = sys.argv[3] if len(sys.argv) > 3 else "development"
    
    # Validate arguments
    if platform not in ["android", "ios", "all"]:
        print(f"❌ Invalid platform: {platform}")
        show_help()
        sys.exit(1)
    
    if environment not in ["development", "staging", "production"]:
        print(f"❌ Invalid environment: {environment}")
        show_help()
        sys.exit(1)
    
    if build_and_deploy(project_path, platform, environment):
        sys.exit(0)
    else:
        sys.exit(1)

if __name__ == "__main__":
    main()
