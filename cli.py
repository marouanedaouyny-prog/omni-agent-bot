#!/usr/bin/env python
"""OmniAgent CLI tool."""
import argparse
import subprocess
import sys
import os
from pathlib import Path


def run_command(cmd: list, description: str = None):
    """Run a shell command."""
    if description:
        print(f"\n📋 {description}...")
    try:
        result = subprocess.run(cmd, check=True)
        return result.returncode == 0
    except subprocess.CalledProcessError as e:
        print(f"❌ Error: {e}")
        return False


def check_docker():
    """Check if Docker is installed."""
    try:
        subprocess.run(["docker", "--version"], capture_output=True, check=True)
        return True
    except:
        return False


def check_python():
    """Check Python version."""
    version = sys.version_info
    if version.major >= 3 and version.minor >= 11:
        return True
    return False


def check_node():
    """Check Node.js installation."""
    try:
        subprocess.run(["node", "--version"], capture_output=True, check=True)
        return True
    except:
        return False


def setup_env():
    """Setup environment file."""
    env_file = Path(".env")
    if not env_file.exists():
        print("📝 Creating .env file...")
        env_content = """# Gemini API Configuration
GEMINI_API_KEY=your_gemini_api_key_here

# API Configuration
API_HOST=0.0.0.0
API_PORT=8000

# LLM Configuration
LLM_MODEL=gemini-2.5-flash
LLM_TEMPERATURE=0.7

# Database
DATABASE_URL=sqlite:///./omniagent.db

# Security
ALLOW_SHELL_ACCESS=true
SANDBOX_MODE=false

# Logging
LOG_LEVEL=INFO
"""
        env_file.write_text(env_content)
        print("✅ .env file created. Please update GEMINI_API_KEY")
        return False
    return True


def cmd_setup(args):
    """Setup OmniAgent."""
    print("🔧 Setting up OmniAgent...\n")
    
    # Check requirements
    print("📦 Checking requirements...")
    has_docker = check_docker()
    has_python = check_python()
    has_node = check_node()
    
    if has_docker:
        print("  ✅ Docker found")
    else:
        print("  ⚠️ Docker not found (optional for local dev)")
    
    if has_python:
        print("  ✅ Python 3.11+ found")
    else:
        print("  ⚠️ Python 3.11+ not found")
    
    if has_node:
        print("  ✅ Node.js found")
    else:
        print("  ⚠️ Node.js not found")
    
    # Setup env
    has_env = setup_env()
    if not has_env:
        print("\n⚠️ Please update .env with your Gemini API key")
        return
    
    # Install dependencies
    if args.local:
        print("\n📥 Installing local dependencies...")
        
        if has_python:
            run_command(
                ["pip", "install", "-r", "backend/requirements.txt"],
                "Installing backend dependencies"
            )
        
        if has_node:
            run_command(
                ["npm", "install"],
                "Installing frontend dependencies",
            )
            os.chdir("frontend")
    
    print("\n✅ Setup complete!")


def cmd_run(args):
    """Run OmniAgent."""
    if args.docker:
        print("🐳 Starting with Docker Compose...\n")
        run_command(
            ["docker-compose", "up", "--build"],
            "Building and starting containers"
        )
    elif args.backend:
        print("🔧 Starting backend...\n")
        os.chdir("backend")
        run_command(
            ["python", "-m", "uvicorn", "api.main:app", "--reload"],
            "Starting FastAPI server"
        )
    elif args.frontend:
        print("🎨 Starting frontend...\n")
        os.chdir("frontend")
        run_command(
            ["npm", "run", "dev"],
            "Starting Vite dev server"
        )
    else:
        print("Usage: omniagent run [--docker|--backend|--frontend]")


def cmd_test(args):
    """Run tests."""
    print("🧪 Running tests...\n")
    
    # Backend tests
    os.chdir("backend")
    run_command(
        ["python", "-m", "pytest", "-v"],
        "Running backend tests"
    )
    
    # Frontend tests
    os.chdir("../frontend")
    run_command(
        ["npm", "run", "test"],
        "Running frontend tests"
    )


def cmd_build(args):
    """Build OmniAgent."""
    if args.docker:
        print("🐳 Building Docker images...\n")
        run_command(
            ["docker-compose", "build"],
            "Building Docker images"
        )
    elif args.backend:
        print("🔧 Building backend...\n")
        # Backend doesn't need building
        print("✅ Backend ready")
    elif args.frontend:
        print("🎨 Building frontend...\n")
        os.chdir("frontend")
        run_command(
            ["npm", "run", "build"],
            "Building frontend"
        )


def cmd_stop(args):
    """Stop OmniAgent."""
    print("🛑 Stopping OmniAgent...\n")
    run_command(
        ["docker-compose", "down"],
        "Stopping containers"
    )


def main():
    """Main CLI entry point."""
    parser = argparse.ArgumentParser(
        description="OmniAgent CLI - Multi-Agent AI Automation System"
    )
    
    subparsers = parser.add_subparsers(dest="command")
    
    # Setup command
    setup_parser = subparsers.add_parser("setup", help="Setup OmniAgent")
    setup_parser.add_argument("--local", action="store_true", help="Local setup")
    setup_parser.set_defaults(func=cmd_setup)
    
    # Run command
    run_parser = subparsers.add_parser("run", help="Run OmniAgent")
    run_group = run_parser.add_mutually_exclusive_group()
    run_group.add_argument("--docker", action="store_true", help="Run with Docker")
    run_group.add_argument("--backend", action="store_true", help="Run backend only")
    run_group.add_argument("--frontend", action="store_true", help="Run frontend only")
    run_parser.set_defaults(func=cmd_run, docker=True)
    
    # Test command
    test_parser = subparsers.add_parser("test", help="Run tests")
    test_parser.set_defaults(func=cmd_test)
    
    # Build command
    build_parser = subparsers.add_parser("build", help="Build OmniAgent")
    build_group = build_parser.add_mutually_exclusive_group()
    build_group.add_argument("--docker", action="store_true", help="Build Docker")
    build_group.add_argument("--backend", action="store_true", help="Build backend")
    build_group.add_argument("--frontend", action="store_true", help="Build frontend")
    build_parser.set_defaults(func=cmd_build, docker=True)
    
    # Stop command
    stop_parser = subparsers.add_parser("stop", help="Stop OmniAgent")
    stop_parser.set_defaults(func=cmd_stop)
    
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        return
    
    args.func(args)


if __name__ == "__main__":
    main()
