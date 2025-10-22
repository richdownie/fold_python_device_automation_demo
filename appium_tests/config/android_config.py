"""
Android Emulator Configuration for Fold App Testing

TODO: When you get the Fold app APK, follow these steps:

1. Start the Android emulator:
   $ export ANDROID_HOME=/opt/homebrew/share/android-commandlinetools
   $ export ANDROID_SDK_ROOT=/opt/homebrew/share/android-commandlinetools
   $ emulator -avd Pixel_4_API_34 &

2. Install the Fold APK on the emulator:
   $ adb install /path/to/fold.apk

3. Get the package name:
   $ adb shell pm list packages | grep fold
   Example output: package:com.foldapp

4. Get the main activity:
   $ adb shell dumpsys package com.foldapp | grep -A 1 "MAIN"
   Look for something like: com.foldapp/.MainActivity

5. Update the appPackage and appActivity in .env file

6. Start Appium server with Android environment:
   $ export ANDROID_HOME=/opt/homebrew/share/android-commandlinetools
   $ export ANDROID_SDK_ROOT=/opt/homebrew/share/android-commandlinetools
   $ appium &

7. Run the tests:
   $ pytest appium_tests/tests/test_home_page.py --platform android -v
"""

import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()


class AndroidConfig:
    """Configuration for Android emulator and Fold app"""

    # Appium Server Configuration
    APPIUM_SERVER = os.getenv("APPIUM_SERVER_URL", "http://localhost:4723")

    # Android Emulator Capabilities
    CAPABILITIES = {
        "platformName": "Android",
        "platformVersion": os.getenv("ANDROID_VERSION", "14.0"),  # Android API 34
        "deviceName": os.getenv("ANDROID_DEVICE_NAME", "Android Emulator"),
        "automationName": "UiAutomator2",

        # App Configuration - Currently using Android Settings app for testing
        # TODO: Replace with your Fold app package and activity (see instructions above)
        "appPackage": os.getenv("ANDROID_APP_PACKAGE", "com.android.settings"),
        "appActivity": os.getenv("ANDROID_APP_ACTIVITY", ".Settings"),

        # Alternative: Use APK path to install and launch automatically
        # "app": os.getenv("ANDROID_APK_PATH"),  # Set in .env when you have the APK

        # Additional Settings
        "noReset": True,  # Don't reset app state between sessions
        "fullReset": False,
        "autoGrantPermissions": True,  # Auto grant app permissions

        # Performance Settings
        "newCommandTimeout": 300,
        "adbExecTimeout": 60000,  # Timeout for adb commands

        # Optional: Specify emulator name if you have multiple
        # "avd": os.getenv("ANDROID_AVD_NAME"),  # Your AVD name from Android Studio

        # Optional: Specify UDID if you have multiple devices
        # "udid": os.getenv("ANDROID_DEVICE_UDID"),
    }

    # Test Settings
    IMPLICIT_WAIT = int(os.getenv("IMPLICIT_WAIT", "10"))
    EXPLICIT_WAIT = int(os.getenv("EXPLICIT_WAIT", "20"))

    # Screenshots
    SCREENSHOT_PATH = "appium_tests/screenshots"

    @classmethod
    def get_capabilities(cls):
        """Returns a copy of capabilities"""
        return cls.CAPABILITIES.copy()
