#!/usr/bin/env python3
"""
Career Guidance AI - Setup Script
This script helps set up and run the Career Guidance AI application.
"""

import os
import sys
import subprocess
import platform

def run_command(command, cwd=None):
    """Run a command and return success status"""
    try:
        result = subprocess.run(command, shell=True, check=True, cwd=cwd, 
                              capture_output=True, text=True)
        print(f"✅ {command}")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ {command}")
        print(f"Error: {e.stderr}")
        return False

def check_prerequisites():
    """Check if required software is installed"""
    print("🔍 Checking prerequisites...")
    
    # Check Python
    try:
        python_version = subprocess.check_output([sys.executable, "--version"], text=True).strip()
        print(f"✅ {python_version}")
    except:
        print("❌ Python not found")
        return False
    
    # Check Node.js
    try:
        node_version = subprocess.check_output(["node", "--version"], text=True).strip()
        print(f"✅ Node.js {node_version}")
    except:
        print("❌ Node.js not found. Please install Node.js 16+ from https://nodejs.org/")
        return False
    
    # Check npm
    try:
        npm_version = subprocess.check_output(["npm", "--version"], text=True).strip()
        print(f"✅ npm {npm_version}")
    except:
        print("❌ npm not found")
        return False
    
    return True

def setup_backend():
    """Set up the backend"""
    print("\n🐍 Setting up backend...")
    
    backend_dir = "backend"
    if not os.path.exists(backend_dir):
        print(f"❌ Backend directory '{backend_dir}' not found")
        return False
    
    # Install Python dependencies
    if not run_command("pip install -r requirements.txt", cwd=backend_dir):
        return False
    
    print("✅ Backend setup complete!")
    return True

def setup_frontend():
    """Set up the frontend"""
    print("\n⚛️ Setting up frontend...")
    
    frontend_dir = "frontend"
    if not os.path.exists(frontend_dir):
        print(f"❌ Frontend directory '{frontend_dir}' not found")
        return False
    
    # Install Node.js dependencies
    if not run_command("npm install", cwd=frontend_dir):
        return False
    
    print("✅ Frontend setup complete!")
    return True

def run_application():
    """Run the application"""
    print("\n🚀 Starting the application...")
    
    print("Starting backend server...")
    if platform.system() == "Windows":
        backend_cmd = "start cmd /k \"cd backend && uvicorn main:app --reload --host 0.0.0.0 --port 8000\""
        frontend_cmd = "start cmd /k \"cd frontend && npm start\""
    else:
        backend_cmd = "cd backend && uvicorn main:app --reload --host 0.0.0.0 --port 8000 &"
        frontend_cmd = "cd frontend && npm start &"
    
    # Start backend
    subprocess.run(backend_cmd, shell=True)
    
    # Start frontend
    subprocess.run(frontend_cmd, shell=True)
    
    print("\n🌟 Application started!")
    print("📖 Backend API: http://localhost:8000")
    print("🌐 Frontend: http://localhost:3000")
    print("📚 API Documentation: http://localhost:8000/docs")

def main():
    """Main setup function"""
    print("🎓 Career Guidance AI - Setup Script")
    print("=" * 50)
    
    if not check_prerequisites():
        print("\n❌ Prerequisites check failed. Please install required software.")
        sys.exit(1)
    
    if not setup_backend():
        print("\n❌ Backend setup failed.")
        sys.exit(1)
    
    if not setup_frontend():
        print("\n❌ Frontend setup failed.")
        sys.exit(1)
    
    print("\n✅ Setup completed successfully!")
    
    choice = input("\nWould you like to start the application now? (y/n): ").lower().strip()
    if choice in ['y', 'yes']:
        run_application()
    else:
        print("\nTo start the application later, run:")
        print("Backend: cd backend && uvicorn main:app --reload")
        print("Frontend: cd frontend && npm start")

if __name__ == "__main__":
    main()
