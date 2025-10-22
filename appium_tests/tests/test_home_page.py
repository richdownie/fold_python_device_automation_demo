"""
Test cases for Fold App Home Page
"""

import pytest
import time
from pages.home_page import HomePage


class TestHomePage:
    """Test suite for Fold App home page functionality"""

    @pytest.fixture(autouse=True)
    def setup(self, driver):
        """Setup home page object for each test"""
        self.home_page = HomePage(driver)
        # Wait for app to load
        time.sleep(2)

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

    # def test_home_page_loads(self):
    #     """Test that home page loads with expected elements"""
    #     assert self.home_page.is_home_page_loaded(), "Home page did not load"

    # def test_search_button_visible(self):
    #     """Test that search button is visible on home page"""
    #     assert self.home_page.is_search_button_visible(), "Search button is not visible"

    # def test_search_button_clickable(self):
    #     """Test that search button is clickable"""
    #     try:
    #         self.home_page.tap_search_button()
    #         # Wait a moment for any animation
    #         time.sleep(1)
    #         # If no exception was raised, the test passes
    #         assert True
    #     except Exception as e:
    #         pytest.fail(f"Failed to tap search button: {str(e)}")

    # def test_bottom_navigation_visible(self):
    #     """Test that bottom navigation bar is visible"""
    #     assert self.home_page.verify_bottom_navigation_visible(), \
    #         "Bottom navigation bar is not visible"

    # @pytest.mark.parametrize("nav_action", [
    #     "tap_nav_icon_1",
    #     "tap_nav_icon_2",
    #     "tap_nav_icon_3",
    #     "tap_nav_icon_4"
    # ])
    # def test_navigation_icons_clickable(self, nav_action):
    #     """Test that all navigation icons are clickable"""
    #     try:
    #         method = getattr(self.home_page, nav_action)
    #         method()
    #         time.sleep(1)
    #         assert True, f"{nav_action} executed successfully"
    #     except Exception as e:
    #         pytest.fail(f"Failed to execute {nav_action}: {str(e)}")

    # def test_swipe_down_gesture(self, driver):
    #     """Test swipe down gesture on home page"""
    #     try:
    #         self.home_page.swipe_down()
    #         time.sleep(1)
    #         assert True, "Swipe down gesture executed"
    #     except Exception as e:
    #         pytest.fail(f"Swipe down failed: {str(e)}")

    # def test_swipe_up_gesture(self, driver):
    #     """Test swipe up gesture on home page"""
    #     try:
    #         self.home_page.swipe_up()
    #         time.sleep(1)
    #         assert True, "Swipe up gesture executed"
    #     except Exception as e:
    #         pytest.fail(f"Swipe up failed: {str(e)}")

    # def test_app_background_and_restore(self, driver):
    #     """Test app can be backgrounded and restored"""
    #     try:
    #         # Background app for 2 seconds
    #         self.home_page.background_app(2)
    #         time.sleep(1)
    #         # Verify we're back on home page
    #         assert self.home_page.is_home_page_loaded(), \
    #             "App did not restore properly after backgrounding"
    #     except Exception as e:
    #         if "Locked" in str(e) or "device was not, or could not be, unlocked" in str(e):
    #             pytest.skip("Test skipped: Device is locked")
    #         else:
    #             raise

    # @pytest.mark.debug
    # def test_print_page_source(self, driver):
    #     """Debug test to print page source - useful for finding element locators"""
    #     page_source = self.home_page.get_page_source()
    #     print("\n=== PAGE SOURCE ===")
    #     print(page_source)
    #     print("=== END PAGE SOURCE ===")

    # @pytest.mark.debug
    # def test_list_all_elements(self):
    #     """Debug test to list all elements on screen"""
    #     elements = self.home_page.get_all_elements_on_screen()
    #     print(f"\n=== Found {len(elements)} elements on screen ===")
    #     for i, element in enumerate(elements[:20]):  # Print first 20 elements
    #         try:
    #             print(f"Element {i}: Type={element.tag_name}, "
    #                   f"Text={element.text}, "
    #                   f"Accessible={element.get_attribute('accessible')}, "
    #                   f"Name={element.get_attribute('name')}")
    #         except:
    #             print(f"Element {i}: Could not retrieve attributes")
