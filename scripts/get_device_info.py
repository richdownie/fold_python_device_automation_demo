#!/usr/bin/env python3
"""
Script to automatically get iOS device information
Helps with configuring ios_config.py
"""

import subprocess


def run_command(command):
    """Run a command and return the output"""
    try:
        result = subprocess.run(
            command,
            shell=True,
            capture_output=True,
            text=True,
            timeout=10
        )
        if result.returncode == 0:
            return result.stdout.strip()
        return None
    except Exception as e:
        print(f"Error running command: {e}")
        return None


def get_device_udid():
    """Get connected device UDID"""
    print("Getting device UDID...")
    output = run_command("xcrun xctrace list devices")
    if output:
        lines = output.split('\n')
        for line in lines:
            if '(' in line and ')' in line and 'Simulator' not in line:
                # Extract UDID from line
                start = line.find('(') + 1
                end = line.find(')')
                udid = line[start:end]
                if len(udid) in [25, 40]:  # Valid UDID length
                    return udid
    return None


def get_device_name():
    """Get device name"""
    print("Getting device name...")
    output = run_command("xcrun xctrace list devices")
    if output:
        lines = output.split('\n')
        for line in lines:
            if '(' in line and ')' in line and 'Simulator' not in line:
                device_name = line.split('(')[0].strip()
                return device_name
    return None


def get_ios_version():
    """Get iOS version"""
    print("Getting iOS version...")
    # Try ideviceinfo
    version = run_command("ideviceinfo -k ProductVersion 2>/dev/null")
    if version:
        return version

    # Fallback: parse from xctrace output
    output = run_command("xcrun xctrace list devices")
    if output:
        lines = output.split('\n')
        for line in lines:
            if '(' in line and ')' in line and 'Simulator' not in line:
                # Try to extract version from parentheses
                import re
                match = re.search(r'\((\d+\.\d+)', line)
                if match:
                    return match.group(1)
    return None


def get_bundle_id(app_name="fold"):
    """Get bundle ID for an app"""
    print(f"Searching for bundle ID containing '{app_name}'...")
    output = run_command(f"ideviceinstaller -l 2>/dev/null | grep -i {app_name}")
    if output:
        lines = output.split('\n')
        for line in lines:
            # Bundle IDs are typically in format: com.company.app
            import re
            match = re.search(r'([a-zA-Z0-9]+\.[a-zA-Z0-9]+\.[a-zA-Z0-9]+[a-zA-Z0-9\.]*)', line)
            if match:
                return match.group(1)
    return None


def main():
    """Get all device information"""
    print("\n" + "=" * 60)
    print("iOS DEVICE INFORMATION GETTER")
    print("=" * 60)
    print("\nMake sure your iPhone 13 Pro is:")
    print("  1. Connected via USB")
    print("  2. Unlocked")
    print("  3. Trusted (accept 'Trust This Computer' if prompted)")
    print("\n" + "=" * 60 + "\n")

    # Get device info
    device_info = {}

    udid = get_device_udid()
    if udid:
        device_info['udid'] = udid
        print(f"✓ Device UDID: {udid}")
    else:
        print("✗ Could not get device UDID")

    device_name = get_device_name()
    if device_name:
        device_info['deviceName'] = device_name
        print(f"✓ Device Name: {device_name}")
    else:
        print("✗ Could not get device name")

    ios_version = get_ios_version()
    if ios_version:
        device_info['platformVersion'] = ios_version
        print(f"✓ iOS Version: {ios_version}")
    else:
        print("✗ Could not get iOS version")

    bundle_id = get_bundle_id("fold")
    if bundle_id:
        device_info['bundleId'] = bundle_id
        print(f"✓ Bundle ID: {bundle_id}")
    else:
        print("✗ Could not find Fold app bundle ID")
        print("  Try: ideviceinstaller -l | grep -i fold")

    # Print configuration
    print("\n" + "=" * 60)
    print("CONFIGURATION FOR ios_config.py")
    print("=" * 60)

    if device_info:
        print("\nUpdate these values in appium_tests/config/ios_config.py:\n")
        print("CAPABILITIES = {")
        print('    "platformName": "iOS",')
        if 'platformVersion' in device_info:
            print(f'    "platformVersion": "{device_info["platformVersion"]}",')
        if 'deviceName' in device_info:
            print(f'    "deviceName": "{device_info["deviceName"]}",')
        if 'udid' in device_info:
            print(f'    "udid": "{device_info["udid"]}",')
        if 'bundleId' in device_info:
            print(f'    "bundleId": "{device_info["bundleId"]}",')
        print('    "automationName": "XCUITest",')
        print('    # ... other settings ...')
        print("}")

        # Save to .env file option
        print("\n" + "=" * 60)
        response = input("\nWould you like to create/update .env file? (y/n): ")
        if response.lower() == 'y':
            try:
                with open('.env', 'w') as f:
                    f.write("# iOS Device Configuration\n")
                    if 'udid' in device_info:
                        f.write(f"IOS_DEVICE_UDID={device_info['udid']}\n")
                    if 'deviceName' in device_info:
                        f.write(f"IOS_DEVICE_NAME={device_info['deviceName']}\n")
                    if 'platformVersion' in device_info:
                        f.write(f"IOS_VERSION={device_info['platformVersion']}\n")
                    if 'bundleId' in device_info:
                        f.write(f"APP_BUNDLE_ID={device_info['bundleId']}\n")
                print("✓ .env file created successfully")
            except Exception as e:
                print(f"✗ Error creating .env file: {e}")
    else:
        print("\nCould not retrieve device information.")
        print("Please ensure:")
        print("  1. Device is connected and unlocked")
        print("  2. libimobiledevice is installed: brew install libimobiledevice")
        print("  3. Xcode Command Line Tools are installed")

    print("\n" + "=" * 60)


if __name__ == "__main__":
    main()
