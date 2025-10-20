#!/usr/bin/env python3
"""
Script to check Appium and iOS device setup
Run this before executing tests to verify everything is configured correctly
"""

import subprocess
import sys
import os


def run_command(command, description):
    """Run a shell command and return the result"""
    print(f"\n{'=' * 60}")
    print(f"Checking: {description}")
    print(f"{'=' * 60}")
    try:
        result = subprocess.run(
            command,
            shell=True,
            capture_output=True,
            text=True,
            timeout=10
        )
        if result.returncode == 0:
            print(f"✓ SUCCESS")
            if result.stdout.strip():
                print(f"Output: {result.stdout.strip()}")
            return True
        else:
            print(f"✗ FAILED")
            if result.stderr.strip():
                print(f"Error: {result.stderr.strip()}")
            return False
    except Exception as e:
        print(f"✗ ERROR: {str(e)}")
        return False


def check_python_packages():
    """Check if required Python packages are installed"""
    print(f"\n{'=' * 60}")
    print("Checking Python Packages")
    print(f"{'=' * 60}")

    packages = [
        "appium-python-client",
        "pytest",
        "selenium"
    ]

    all_installed = True
    for package in packages:
        try:
            __import__(package.replace("-", "_"))
            print(f"✓ {package} installed")
        except ImportError:
            print(f"✗ {package} NOT installed")
            all_installed = False

    return all_installed


def check_ios_device():
    """Check for connected iOS devices"""
    print(f"\n{'=' * 60}")
    print("Checking Connected iOS Devices")
    print(f"{'=' * 60}")

    try:
        result = subprocess.run(
            ["xcrun", "xctrace", "list", "devices"],
            capture_output=True,
            text=True,
            timeout=10
        )

        if result.returncode == 0:
            lines = result.stdout.split('\n')
            real_devices = [line for line in lines if '(' in line and ')' in line and 'Simulator' not in line]

            if real_devices:
                print(f"✓ Found {len(real_devices)} real device(s):")
                for device in real_devices:
                    print(f"  - {device.strip()}")
                return True
            else:
                print("✗ No real devices found (only simulators detected)")
                return False
        else:
            print("✗ Could not list devices")
            return False
    except Exception as e:
        print(f"✗ ERROR: {str(e)}")
        return False


def main():
    """Run all setup checks"""
    print("\n" + "=" * 60)
    print("APPIUM iOS TEST SETUP CHECKER")
    print("=" * 60)

    checks = {
        "Node.js": ("node --version", "Node.js installation"),
        "npm": ("npm --version", "npm installation"),
        "Appium": ("appium --version", "Appium installation"),
        "Xcode Command Line Tools": ("xcode-select -p", "Xcode Command Line Tools"),
        "libimobiledevice": ("which idevice_id", "libimobiledevice tools"),
        "Python 3": ("python3 --version", "Python 3 installation"),
    }

    results = {}
    for name, (command, description) in checks.items():
        results[name] = run_command(command, description)

    # Check Python packages
    results["Python Packages"] = check_python_packages()

    # Check iOS devices
    results["iOS Device"] = check_ios_device()

    # Check Appium server
    results["Appium Server"] = run_command(
        "curl -s http://localhost:4723/status | python3 -m json.tool",
        "Appium Server (must be running in another terminal)"
    )

    # Summary
    print(f"\n{'=' * 60}")
    print("SUMMARY")
    print(f"{'=' * 60}")

    for check, passed in results.items():
        status = "✓ PASS" if passed else "✗ FAIL"
        print(f"{check:.<50} {status}")

    all_passed = all(results.values())

    print(f"\n{'=' * 60}")
    if all_passed:
        print("✓ ALL CHECKS PASSED - Ready to run tests!")
        print(f"{'=' * 60}")
        print("\nNext steps:")
        print("1. If Appium server is not running, start it: appium")
        print("2. Update appium_tests/config/ios_config.py with your device details")
        print("3. Run tests: cd appium_tests && pytest tests/ -v")
        return 0
    else:
        print("✗ SOME CHECKS FAILED - Please fix the issues above")
        print(f"{'=' * 60}")
        print("\nRefer to README.md for setup instructions")
        return 1


if __name__ == "__main__":
    sys.exit(main())
