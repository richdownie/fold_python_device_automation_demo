#!/bin/bash

echo "========================================================================"
echo "FOLD APP APPIUM TEST SETUP - INSTALLATION SCRIPT"
echo "========================================================================"
echo ""

# Colors for output
GREEN='\033[0;32m'
RED='\033[0;31m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Function to print status
print_status() {
    if [ $? -eq 0 ]; then
        echo -e "${GREEN}✓${NC} $1"
    else
        echo -e "${RED}✗${NC} $1"
        return 1
    fi
}

echo "Step 1: Installing Appium globally"
echo "------------------------------------------------------------------------"
npm install -g appium
print_status "Appium installed"
echo ""

echo "Step 2: Installing Appium XCUITest driver"
echo "------------------------------------------------------------------------"
appium driver install xcuitest
print_status "XCUITest driver installed"
echo ""

echo "Step 3: Setting up Python virtual environment"
echo "------------------------------------------------------------------------"
if [ ! -d "venv" ]; then
    python3 -m venv venv
    print_status "Virtual environment created"
else
    echo -e "${YELLOW}⚠${NC} Virtual environment already exists"
fi
echo ""

echo "Step 4: Activating virtual environment and installing packages"
echo "------------------------------------------------------------------------"
source venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
print_status "Python packages installed"
echo ""

echo "Step 5: Verifying installation"
echo "------------------------------------------------------------------------"
echo -n "Appium version: "
appium --version

echo -n "Python packages: "
python -c "import appium; import pytest; print('✓ Installed')"
echo ""

echo "========================================================================"
echo "INSTALLATION COMPLETE!"
echo "========================================================================"
echo ""
echo "Your configuration:"
echo "  Device: RB (00008110-00016C913650401E)"
echo "  iOS: 18.6"
echo "  Bundle ID: com.foldapp"
echo ""
echo "Next steps:"
echo "  1. Make sure your iPhone is connected and unlocked"
echo "  2. Open the Fold app on your iPhone"
echo "  3. Start Appium server in a new terminal:"
echo "     appium"
echo ""
echo "  4. Run tests (in this terminal):"
echo "     source venv/bin/activate"
echo "     cd appium_tests"
echo "     pytest tests/test_map_page.py::TestMapPage::test_map_view_loads -v"
echo ""
echo "Or use make commands:"
echo "  make test              # Run all tests"
echo "  make test-verbose      # Run with detailed output"
echo "  make test-debug        # Find element locators"
echo ""
echo "========================================================================"
