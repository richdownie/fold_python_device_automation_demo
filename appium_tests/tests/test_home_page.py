"""
Test cases for Fold App Home Page
"""

import pytest


class TestHomePage:
    """Test suite for Fold App home page functionality"""

    def test_app_launches_successfully(self, driver):
        """Test that the Fold app launches successfully"""
        # Check platform and verify appropriate capability
        platform = driver.capabilities.get('platformName', '').lower()

        if platform == 'android':
            # For Android, check appPackage
            app_id = driver.capabilities.get('appPackage')
            assert app_id is not None, "App did not launch"
            print(f"\n✅ App launched successfully!")
            print(f"   Package: {app_id}")
            print(f"   Device: {driver.capabilities.get('deviceName')}")
            print(f"   Android Version: {driver.capabilities.get('platformVersion')}")
        else:
            # For iOS, check bundleId
            bundle_id = driver.capabilities.get('bundleId') or driver.capabilities.get('CFBundleIdentifier')
            assert bundle_id is not None, "App did not launch"
            print(f"\n✅ App launched successfully!")
            print(f"   Bundle ID: {bundle_id}")
            print(f"   Device: {driver.capabilities.get('deviceName')}")
            print(f"   iOS Version: {driver.capabilities.get('platformVersion')}")
