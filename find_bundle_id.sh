#!/bin/bash

echo "======================================================================"
echo "FOLD APP BUNDLE ID FINDER"
echo "======================================================================"
echo ""

# Method 1: Using ideviceinstaller
echo "Method 1: Using ideviceinstaller"
echo "----------------------------------------------------------------------"
if command -v ideviceinstaller &> /dev/null; then
    echo "Searching for 'fold' in installed apps..."
    ideviceinstaller -l | grep -i fold
    echo ""
else
    echo "❌ ideviceinstaller not installed"
    echo "   Install with: brew install ideviceinstaller"
    echo ""
fi

# Method 2: Using Xcode
echo "Method 2: Using Xcode"
echo "----------------------------------------------------------------------"
echo "1. Open Xcode"
echo "2. Go to Window → Devices and Simulators"
echo "3. Select your device 'RB (00008110-00016C913650401E)'"
echo "4. Look for the Fold app in the Installed Apps section"
echo "5. Right-click the app → Show Container"
echo "6. The bundle ID will be visible"
echo ""

# Method 3: Using instruments
echo "Method 3: Using instruments command"
echo "----------------------------------------------------------------------"
echo "Running: xcrun instruments -s devices -w '00008110-00016C913650401E'"
echo ""
xcrun instruments -s devices -w '00008110-00016C913650401E' 2>/dev/null || echo "❌ Could not query device"
echo ""

# Method 4: Check if app is running
echo "Method 4: If the Fold app is currently running on your device"
echo "----------------------------------------------------------------------"
echo "1. Open the Fold app on your iPhone"
echo "2. Run this command while the app is open:"
echo ""
echo "   ideviceinfo -u 00008110-00016C913650401E -k CFBundleIdentifier"
echo ""
echo "   OR use Appium Inspector to inspect the running app"
echo ""

# Instructions
echo "======================================================================"
echo "NEXT STEPS"
echo "======================================================================"
echo ""
echo "Once you find the bundle ID:"
echo "1. Update appium_tests/config/ios_config.py"
echo "   Change: \"bundleId\": \"com.fold.app\""
echo "   To:     \"bundleId\": \"your.actual.bundle.id\""
echo ""
echo "2. Or update .env file:"
echo "   Change: APP_BUNDLE_ID=com.fold.app"
echo "   To:     APP_BUNDLE_ID=your.actual.bundle.id"
echo ""
echo "======================================================================"
