"""
iOS Device Configuration for Fold App Testing
"""

class iOSConfig:
    """Configuration for iOS device and Fold app"""

    # Appium Server Configuration
    APPIUM_SERVER = "http://localhost:4723"

    # iOS Device Capabilities
    CAPABILITIES = {
        "platformName": "iOS",
        "platformVersion": "18.6",
        "deviceName": "RB",
        "udid": "00008110-00016C913650401E",
        "automationName": "XCUITest",

        # App Configuration
        "bundleId": "com.foldapp",  # Update with actual bundle ID from ideviceinstaller -l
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
        "updatedWDABundleId": "com.rb.WebDriverAgentRunner",
        "xcodeOrgId": "",  # Your Apple Team ID for real device testing
        "xcodeSigningId": "iPhone Developer",
        "allowProvisioningUpdates": True,  # Allow Xcode to update provisioning profiles
    }

    # Test Settings
    IMPLICIT_WAIT = 10
    EXPLICIT_WAIT = 20

    # Screenshots
    SCREENSHOT_PATH = "appium_tests/screenshots"

    @classmethod
    def get_capabilities(cls):
        """Returns a copy of capabilities"""
        return cls.CAPABILITIES.copy()
