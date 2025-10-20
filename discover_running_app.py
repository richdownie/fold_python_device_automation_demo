#!/usr/bin/env python3
"""
Discover bundle ID of currently running app on connected iOS device
This script attempts to find the Fold app bundle ID when it's running
"""

import subprocess
import time


def run_command(command):
    """Run a command and return output"""
    try:
        result = subprocess.run(
            command,
            shell=True,
            capture_output=True,
            text=True,
            timeout=10
        )
        return result.stdout.strip() if result.returncode == 0 else None
    except Exception as e:
        return None


def main():
    print("=" * 70)
    print("FOLD APP BUNDLE ID DISCOVERY")
    print("=" * 70)
    print("\n⚠️  IMPORTANT: Make sure the Fold app is OPEN on your iPhone now!")
    print("\nWaiting 5 seconds for you to open the app...")

    for i in range(5, 0, -1):
        print(f"   {i}...", end="\r")
        time.sleep(1)

    print("\n\n" + "=" * 70)
    print("Attempting to discover bundle ID...")
    print("=" * 70)

    device_udid = "00008110-00016C913650401E"

    # Method 1: Try ideviceinfo
    print("\n[1] Using ideviceinfo...")
    cmd = f"ideviceinfo -u {device_udid} 2>/dev/null | grep -i 'bundle\\|identifier'"
    output = run_command(cmd)
    if output:
        print(f"✓ Found: {output}")
    else:
        print("✗ ideviceinfo not available or no output")

    # Method 2: Try instruments
    print("\n[2] Using instruments...")
    cmd = f"instruments -s devices | grep -i '{device_udid}'"
    output = run_command(cmd)
    if output:
        print(f"✓ Device: {output}")
    else:
        print("✗ No output from instruments")

    # Method 3: Try xcrun simctl (works for simulators, not devices)
    print("\n[3] Checking Xcode developer tools...")
    cmd = "xcode-select -p"
    output = run_command(cmd)
    if output:
        print(f"✓ Xcode path: {output}")
    else:
        print("✗ Xcode command line tools not found")

    # Instructions
    print("\n" + "=" * 70)
    print("MANUAL METHODS TO FIND BUNDLE ID")
    print("=" * 70)

    print("\n📱 METHOD 1: Using Xcode (Easiest)")
    print("-" * 70)
    print("1. Keep the Fold app OPEN on your iPhone")
    print("2. Open Xcode on your Mac")
    print("3. Press: ⇧⌘2 (or Window → Devices and Simulators)")
    print("4. Select your device: 'RB (00008110-00016C913650401E)'")
    print("5. Look at the 'Installed Apps' section")
    print("6. Find 'Fold' in the list")
    print("7. Click on it - the bundle ID will be shown")
    print("   (Should look like: com.fold.app or com.pillow.fold or similar)")

    print("\n🔧 METHOD 2: Install libimobiledevice")
    print("-" * 70)
    print("Run these commands:")
    print("  brew install libimobiledevice ideviceinstaller")
    print("  ideviceinstaller -u 00008110-00016C913650401E -l | grep -i fold")

    print("\n🔍 METHOD 3: Using Appium Inspector")
    print("-" * 70)
    print("1. Install Appium Inspector:")
    print("   https://github.com/appium/appium-inspector/releases")
    print("2. Start Appium server: appium")
    print("3. Open Appium Inspector")
    print("4. Enter these capabilities:")
    print('   {')
    print('     "platformName": "iOS",')
    print('     "platformVersion": "18.6",')
    print('     "deviceName": "RB",')
    print('     "udid": "00008110-00016C913650401E",')
    print('     "automationName": "XCUITest"')
    print('   }')
    print("5. Click 'Start Session'")
    print("6. The bundle ID should appear in the capabilities")

    print("\n" + "=" * 70)
    print("COMMON BUNDLE ID PATTERNS")
    print("=" * 70)
    print("\nBased on the app name 'Fold', the bundle ID is likely:")
    print("  • com.fold.app")
    print("  • com.fold.mobile")
    print("  • com.fold.ios")
    print("  • com.foldapp.fold")
    print("  • co.fold.app")
    print("  • io.fold.app")
    print("\nOnce you find it, update: appium_tests/config/ios_config.py")

    print("\n" + "=" * 70)


if __name__ == "__main__":
    main()
