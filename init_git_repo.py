#!/usr/bin/env python3
"""
Git Repository Initialization Script for Smart Home Security System Project

This script helps set up the Git repository and provides instructions
for uploading to GitHub.

Usage:
    python init_git_repo.py
"""

import os
import sys
import subprocess
import platform

def print_header():
    """Print a formatted header."""
    print("=" * 70)
    print("SMART HOME SECURITY SYSTEM - GIT REPOSITORY SETUP")
    print("=" * 70)
    print()

def check_git_installation():
    """Check if Git is installed and accessible."""
    print("Checking Git installation...")
    try:
        result = subprocess.run(['git', '--version'], 
                              capture_output=True, 
                              text=True, 
                              check=True)
        print(f"✓ Git found: {result.stdout.strip()}")
        return True
    except (subprocess.CalledProcessError, FileNotFoundError):
        print("✗ Git is not installed or not in PATH")
        print("\nPlease install Git from: https://git-scm.com/downloads")
        return False

def initialize_git_repo():
    """Initialize a new Git repository."""
    print("\nInitializing Git repository...")
    
    # Check if already a Git repository
    if os.path.exists('.git'):
        print("✓ Git repository already initialized")
        return True
    
    try:
        subprocess.run(['git', 'init'], check=True)
        print("✓ Git repository initialized")
        
        # Configure basic settings
        subprocess.run(['git', 'config', 'user.name', 'Smart Home Project'], check=False)
        subprocess.run(['git', 'config', 'user.email', 'project@example.com'], check=False)
        
        return True
    except subprocess.CalledProcessError as e:
        print(f"✗ Failed to initialize Git repository: {e}")
        return False

def add_files_to_git():
    """Add all project files to Git."""
    print("\nAdding files to Git...")
    
    try:
        # Add all files
        subprocess.run(['git', 'add', '.'], check=True)
        
        # Check what files were added
        result = subprocess.run(['git', 'status', '--short'], 
                              capture_output=True, 
                              text=True, 
                              check=True)
        
        file_count = len([line for line in result.stdout.strip().split('\n') if line])
        print(f"✓ Added {file_count} files to staging area")
        
        # Show file list
        if file_count > 0:
            print("\nFiles to be committed:")
            for line in result.stdout.strip().split('\n'):
                if line:
                    print(f"  {line}")
        
        return True
    except subprocess.CalledProcessError as e:
        print(f"✗ Failed to add files: {e}")
        return False

def create_initial_commit():
    """Create the initial commit."""
    print("\nCreating initial commit...")
    
    try:
        commit_message = "Initial commit: Smart Home Security System Project"
        subprocess.run(['git', 'commit', '-m', commit_message], check=True)
        
        # Verify commit
        result = subprocess.run(['git', 'log', '--oneline', '-1'], 
                              capture_output=True, 
                              text=True, 
                              check=True)
        print(f"✓ Created commit: {result.stdout.strip()}")
        
        return True
    except subprocess.CalledProcessError as e:
        print(f"✗ Failed to create commit: {e}")
        return False

def print_github_instructions():
    """Print instructions for uploading to GitHub."""
    print("\n" + "=" * 70)
    print("GITHUB UPLOAD INSTRUCTIONS")
    print("=" * 70)
    
    instructions = """
1. CREATE A NEW REPOSITORY ON GITHUB:
   - Go to https://github.com/new
   - Repository name: smart-home-security-system (or your preferred name)
   - Description: "Arduino-based smart home security and environmental monitoring system"
   - Choose Public or Private
   - DO NOT initialize with README, .gitignore, or license
   - Click "Create repository"

2. ADD REMOTE AND PUSH:
   Copy the commands shown after repository creation:

   git remote add origin https://github.com/YOUR_USERNAME/REPOSITORY_NAME.git
   git branch -M main
   git push -u origin main

3. ALTERNATIVE METHOD (if using master branch):
   git remote add origin https://github.com/YOUR_USERNAME/REPOSITORY_NAME.git
   git push -u origin master

4. VERIFY UPLOAD:
   - Visit your repository page on GitHub
   - Verify all files are present
   - Check the README.md renders correctly

TROUBLESHOOTING:
- If asked for credentials, use a Personal Access Token (PAT)
- Generate PAT: GitHub Settings → Developer settings → Personal access tokens
- Select repo scope for the token
"""
    
    print(instructions)
    
    # Show current remote status
    try:
        result = subprocess.run(['git', 'remote', '-v'], 
                              capture_output=True, 
                              text=True, 
                              check=False)
        if result.stdout.strip():
            print("\nCurrent remote configuration:")
            print(result.stdout)
        else:
            print("\nNo remote repository configured yet.")
    except:
        pass

def print_project_summary():
    """Print a summary of the project structure."""
    print("\n" + "=" * 70)
    print("PROJECT STRUCTURE SUMMARY")
    print("=" * 70)
    
    project_structure = """
smart-home-security-system/
├── README.md                    # Project overview and documentation
├── .gitignore                  # Git ignore rules
├── init_git_repo.py            # This setup script
├── src/
│   └── smart_home_security_system.ino  # Main Arduino code
├── docs/
│   ├── INSTALLATION_GUIDE.md   # Step-by-step setup instructions
│   └── PROJECT_SUMMARY.md      # Comprehensive project summary
├── hardware/
│   └── COMPONENTS.md           # Detailed hardware specifications
└── images/                     # (Optional) Project images/diagrams

TOTAL FILES: 7
TOTAL SIZE: ~30KB
"""
    
    print(project_structure)
    
    # Calculate actual file sizes
    total_size = 0
    file_count = 0
    
    for root, dirs, files in os.walk('.'):
        # Skip .git directory
        dirs[:] = [d for d in dirs if d != '.git']
        
        for file in files:
            # Skip this script in count
            if file == 'init_git_repo.py':
                continue
                
            filepath = os.path.join(root, file)
            try:
                total_size += os.path.getsize(filepath)
                file_count += 1
            except:
                pass
    
    print(f"Actual file count: {file_count}")
    print(f"Total size: {total_size / 1024:.1f} KB")

def create_batch_script():
    """Create a Windows batch script for easy setup."""
    if platform.system() == 'Windows':
        batch_content = """@echo off
echo Smart Home Security System - Git Setup
echo ======================================
echo.

REM Check Git installation
git --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Git is not installed or not in PATH
    echo Please install Git from: https://git-scm.com/downloads
    pause
    exit /b 1
)

echo Git is installed.

REM Initialize repository if not already
if not exist ".git" (
    echo Initializing Git repository...
    git init
    echo ✓ Repository initialized
) else (
    echo Git repository already exists
)

REM Add all files
echo Adding files to Git...
git add .
echo ✓ Files added to staging area

REM Create initial commit
echo Creating initial commit...
git commit -m "Initial commit: Smart Home Security System Project"
echo ✓ Initial commit created

echo.
echo ======================================
echo SETUP COMPLETE!
echo.
echo Next steps:
echo 1. Create a new repository on GitHub
echo 2. Add remote: git remote add origin YOUR_REPO_URL
echo 3. Push: git push -u origin main (or master)
echo.
pause
"""
        
        with open('setup_git.bat', 'w') as f:
            f.write(batch_content)
        
        print("\nCreated Windows batch script: setup_git.bat")
        print("Run this script for automated Git setup on Windows.")

def main():
    """Main function."""
    print_header()
    
    # Check current directory
    current_dir = os.getcwd()
    print(f"Current directory: {current_dir}")
    print()
    
    # Run setup steps
    if not check_git_installation():
        sys.exit(1)
    
    if not initialize_git_repo():
        sys.exit(1)
    
    if not add_files_to_git():
        sys.exit(1)
    
    if not create_initial_commit():
        sys.exit(1)
    
    # Create Windows batch script if on Windows
    if platform.system() == 'Windows':
        create_batch_script()
    
    # Print summaries
    print_project_summary()
    print_github_instructions()
    
    print("\n" + "=" * 70)
    print("SETUP COMPLETE! ✓")
    print("=" * 70)
    print("\nYour project is ready for GitHub upload.")
    print("Follow the instructions above to complete the process.")

if __name__ == "__main__":
    main()