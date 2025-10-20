#!/bin/bash

echo "========================================================================"
echo "WEBDRIVER AGENT SETUP FOR REAL iOS DEVICE"
echo "========================================================================"
echo ""

# Find WebDriverAgent path
WDA_PATH=$(find /Users/rb/.appium -name "WebDriverAgent.xcodeproj" 2>/dev/null | head -1)

if [ -z "$WDA_PATH" ]; then
    WDA_PATH=$(find /opt/homebrew -name "WebDriverAgent.xcodeproj" 2>/dev/null | head -1)
fi

if [ -z "$WDA_PATH" ]; then
    echo "❌ WebDriverAgent project not found"
    echo ""
    echo "It should be installed with appium-xcuitest-driver"
    echo "Try running: appium driver install xcuitest"
    exit 1
fi

WDA_DIR=$(dirname "$WDA_PATH")

echo "✓ Found WebDriverAgent at:"
echo "  $WDA_DIR"
echo ""

echo "========================================================================"
echo "SETUP STEPS"
echo "========================================================================"
echo ""

echo "Step 1: Open WebDriverAgent in Xcode"
echo "------------------------------------------------------------------------"
echo "Run this command:"
echo ""
echo "  open \"$WDA_PATH\""
echo ""
read -p "Press Enter after Xcode opens..."
echo ""

echo "Step 2: Configure Signing (IN XCODE)"
echo "------------------------------------------------------------------------"
echo "In Xcode, follow these steps:"
echo ""
echo "1. Select 'WebDriverAgentRunner' target (left sidebar)"
echo "2. Go to 'Signing & Capabilities' tab"
echo "3. Check 'Automatically manage signing'"
echo "4. Select your Team (Personal Team or Developer Team)"
echo "   - If you don't see a team, add your Apple ID:"
echo "     Xcode → Settings → Accounts → Add Apple ID"
echo ""
echo "5. Change Bundle Identifier to something unique:"
echo "   - Current: com.facebook.WebDriverAgentRunner"
echo "   - Change to: com.yourname.WebDriverAgentRunner"
echo "   - Or: com.$(whoami).WebDriverAgentRunner"
echo ""
echo "6. Also configure the 'WebDriverAgentLib' target:"
echo "   - Select 'WebDriverAgentLib' target"
echo "   - Do the same signing setup"
echo ""
read -p "Press Enter after you've configured signing..."
echo ""

echo "Step 3: Build WebDriverAgent"
echo "------------------------------------------------------------------------"
echo "In Xcode:"
echo "1. Select your iPhone 'RB' as the destination (top bar)"
echo "2. Press ⌘+B (or Product → Build)"
echo "3. Wait for build to complete"
echo ""
read -p "Press Enter after build succeeds..."
echo ""

echo "Step 4: Trust Developer on iPhone"
echo "------------------------------------------------------------------------"
echo "On your iPhone:"
echo "1. Go to Settings → General → VPN & Device Management"
echo "2. Find your Apple ID / Developer profile"
echo "3. Tap 'Trust' and confirm"
echo ""
read -p "Press Enter after trusting developer..."
echo ""

echo "========================================================================"
echo "SETUP COMPLETE!"
echo "========================================================================"
echo ""
echo "Your configuration:"
echo "  Device: RB (00008110-00016C913650401E)"
echo "  Bundle ID: com.foldapp"
echo "  WebDriverAgent: Configured"
echo ""
echo "Now you can run your tests:"
echo "  cd appium_tests"
echo "  source ../venv/bin/activate"
echo "  pytest tests/test_home_page.py::TestHomePage::test_app_launches_successfully -v"
echo ""
echo "========================================================================"
