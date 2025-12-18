#!/bin/bash

##############################################################################
# Governance Drafting Agent (GDA) - Startup Script
# Handles environment checks, dependency installation, and server launch
##############################################################################

set -e  # Exit on error

# Color codes for output
GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m' # No Color

# Script directory
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

print_header() {
    echo ""
    echo -e "${GREEN}╔════════════════════════════════════════════════════════╗${NC}"
    echo -e "${GREEN}║   Governance Drafting Agent (GDA) - Startup Script   ║${NC}"
    echo -e "${GREEN}╚════════════════════════════════════════════════════════╝${NC}"
    echo ""
}

print_info() {
    echo -e "${BLUE}ℹ️  $1${NC}"
}

print_success() {
    echo -e "${GREEN}✅ $1${NC}"
}

print_warning() {
    echo -e "${YELLOW}⚠️  $1${NC}"
}

print_error() {
    echo -e "${RED}❌ $1${NC}"
}

cleanup() {
    print_info "Cleaning up processes..."
    pkill -f "python3 app.py" 2>/dev/null || true
    exit 0
}

trap cleanup SIGINT SIGTERM

check_python() {
    print_info "Checking Python installation..."
    
    if ! command -v python3 &> /dev/null; then
        print_error "Python 3 is not installed!"
        exit 1
    fi
    
    PYTHON_VERSION=$(python3 --version | awk '{print $2}')
    print_success "Python $PYTHON_VERSION found"
}

check_dependencies() {
    print_info "Checking required dependencies..."
    
    if ! python3 -c "import flask, flask_cors, dotenv, openai" &> /dev/null; then
        print_warning "Some dependencies are missing"
        print_info "Installing dependencies from requirements.txt..."
        pip3 install -q -r requirements.txt
        print_success "Dependencies installed"
    else
        print_success "All dependencies are installed"
    fi
}

check_env_file() {
    print_info "Checking environment configuration..."
    
    if [ ! -f ".env" ]; then
        print_error ".env file not found!"
        
        if [ -f ".env.example" ]; then
            print_info "Creating .env from .env.example..."
            cp .env.example .env
            print_warning "⚠️  IMPORTANT: Configure your OPENAI_API_KEY in .env file"
            echo ""
            print_info "Opening .env file for configuration..."
            
            # Try to open with default editor
            if command -v nano &> /dev/null; then
                nano .env
            elif command -v vi &> /dev/null; then
                vi .env
            else
                print_warning "Please manually edit .env file and add your API key"
                open .env 2>/dev/null || true
            fi
            
            read -p "Press Enter after configuring .env file to continue..."
        else
            print_error ".env.example not found!"
            exit 1
        fi
    fi
    
    # Check if API key is configured
    if grep -q "your_api_key_here" .env 2>/dev/null; then
        print_warning "OPENAI_API_KEY appears to be unconfigured"
        print_warning "Please add a valid API key to .env file"
    else
        print_success "Environment file configured"
    fi
}

check_port() {
    local port=$1
    if lsof -Pi :$port -sTCP:LISTEN -t >/dev/null 2>&1; then
        return 1
    else
        return 0
    fi
}

kill_existing_servers() {
    print_info "Checking for existing GDA processes..."
    
    if pgrep -f "python3 app.py" >/dev/null 2>&1; then
        print_warning "Found existing GDA server process"
        print_info "Stopping existing server..."
        pkill -f "python3 app.py" 2>/dev/null || true
        sleep 2
        print_success "Existing server stopped"
    fi
}

start_server() {
    print_info "Starting Governance Drafting Agent..."
    echo ""
    
    # Source .env file to get port
    if [ -f .env ]; then
        export $(cat .env | grep -v '^#' | grep -v '^$' | xargs)
    fi
    
    local PORT=${FLASK_PORT:-5002}
    
    # Check if port is in use
    if ! check_port $PORT; then
        print_error "Port $PORT is already in use!"
        print_info "Please either:"
        echo "  1. Stop the process using port $PORT"
        echo "  2. Change FLASK_PORT in .env file"
        echo ""
        print_info "To find what's using port $PORT, run:"
        echo "  lsof -i :$PORT"
        exit 1
    fi
    
    print_success "Using port: $PORT"
    echo ""
    
    print_info "🚀 Launching Flask server..."
    print_info "🌿 Access the application at: http://localhost:$PORT"
    print_info "🛑 Press Ctrl+C to stop the server"
    echo ""
    echo -e "${GREEN}════════════════════════════════════════════════════════${NC}"
    echo ""
    
    # Start the server
    python3 app.py
}

main() {
    clear
    print_header
    
    check_python
    check_dependencies
    check_env_file
    kill_existing_servers
    
    echo ""
    echo -e "${GREEN}════════════════════════════════════════════════════════${NC}"
    echo -e "${GREEN}All checks passed! Starting application...${NC}"
    echo -e "${GREEN}════════════════════════════════════════════════════════${NC}"
    echo ""
    
    sleep 1
    start_server
}

main
