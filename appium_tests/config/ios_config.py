"""
iOS Device Configuration for Fold App Testing
"""

import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()


class iOSConfig:
    """Configuration for iOS device and Fold app"""

    # Appium Server Configuration
    APPIUM_SERVER = os.getenv("APPIUM_SERVER_URL", "http://localhost:4723")

    # iOS Device Capabilities
    CAPABILITIES = {
        "platformName": "iOS",
        "platformVersion": os.getenv("IOS_VERSION", "18.6"),
        "deviceName": os.getenv("IOS_DEVICE_NAME", "iPhone"),
        "udid": os.getenv("IOS_DEVICE_UDID"),
        "automationName": "XCUITest",

        # App Configuration
        "bundleId": os.getenv("APP_BUNDLE_ID", "com.foldapp"),
        # OR use app path for .app or .ipa file:
        # "app": "/path/to/Fold.app",

        # Additional Settings
        "noReset": True,  # Don't reset app state between sessions
        "fullReset": False,
        "autoAcceptAlerts": True,  # Auto accept system alerts
        "autoDismissAlerts": False,

        # Performance Settings
        "newCommandTimeout": 300,
        "waitForIdleTimeout": 10,
        "shouldWaitForQuiescence": True,

        # WebDriverAgent Settings (for real device)
        "useNewWDA": False,
        "usePrebuiltWDA": False,
        "updatedWDABundleId": os.getenv("WDA_BUNDLE_ID", "com.rb.WebDriverAgentRunner"),
        "xcodeOrgId": os.getenv("XCODE_ORG_ID", ""),  # Your Apple Team ID for real device testing
        "xcodeSigningId": os.getenv("XCODE_SIGNING_ID", "iPhone Developer"),
        "allowProvisioningUpdates": True,  # Allow Xcode to update provisioning profiles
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
