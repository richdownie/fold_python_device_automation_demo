"""
Home Page Object for Fold App
Based on the home screen with search and bottom navigation
"""

from pages.base_page import BasePage
from appium.webdriver.common.appiumby import AppiumBy


class HomePage(BasePage):
    """Page Object for Fold App Home Screen"""

    # Locators based on actual Fold app elements
    # Found using page source analysis

    # Settings Button (visible on home page)
    SETTINGS_BUTTON = (AppiumBy.ACCESSIBILITY_ID, "settingsButton")

    # Bottom Navigation Bar Items (Toolbar elements)
    NAV_HOME = (AppiumBy.ACCESSIBILITY_ID, "Home")
    NAV_BITCOIN = (AppiumBy.ACCESSIBILITY_ID, "BitcoinTab")
    NAV_FOLD_CARD = (AppiumBy.ACCESSIBILITY_ID, "FoldCardTab")
    NAV_SHOP = (AppiumBy.ACCESSIBILITY_ID, "Shop")
    NAV_REWARDS = (AppiumBy.ACCESSIBILITY_ID, "Rewards")

    # Legacy nav icon references for backward compatibility
    NAV_ICON_1 = NAV_HOME
    NAV_ICON_2 = NAV_BITCOIN
    NAV_ICON_3 = NAV_FOLD_CARD
    NAV_ICON_4 = NAV_SHOP

    # App Title
    APP_TITLE = (AppiumBy.ACCESSIBILITY_ID, "Fold")

    def __init__(self, driver):
        super().__init__(driver)

    def is_home_page_loaded(self):
        """Verify home page is loaded by checking for settings button or navigation"""
        return (self.is_element_visible(*self.SETTINGS_BUTTON, timeout=10) or
                self.is_element_visible(*self.NAV_HOME, timeout=10))

    def tap_settings_button(self):
        """Tap the settings button"""
        self.click(*self.SETTINGS_BUTTON)
        return self

    def is_search_button_visible(self):
        """Check if settings button is visible (renamed for compatibility)"""
        return self.is_element_visible(*self.SETTINGS_BUTTON)

    def tap_search_button(self):
        """Tap the settings button (renamed for compatibility)"""
        self.click(*self.SETTINGS_BUTTON)
        return self

    def tap_nav_icon_1(self):
        """Tap first navigation icon (Home)"""
        self.click(*self.NAV_ICON_1)
        return self

    def tap_nav_icon_2(self):
        """Tap second navigation icon (Bitcoin)"""
        self.click(*self.NAV_ICON_2)
        return self

    def tap_nav_icon_3(self):
        """Tap third navigation icon (Fold Card)"""
        self.click(*self.NAV_ICON_3)
        return self

    def tap_nav_icon_4(self):
        """Tap fourth navigation icon (Shop)"""
        self.click(*self.NAV_ICON_4)
        return self

    def get_all_elements_on_screen(self):
        """Get all elements on screen for debugging"""
        return self.find_elements(AppiumBy.XPATH, "//*")

    def verify_bottom_navigation_visible(self):
        """Verify bottom navigation bar is visible"""
        try:
            return (
                self.is_element_present(*self.NAV_HOME, timeout=5) or
                self.is_element_present(*self.NAV_BITCOIN, timeout=5) or
                self.is_element_present(*self.NAV_FOLD_CARD, timeout=5) or
                self.is_element_present(*self.NAV_SHOP, timeout=5) or
                self.is_element_present(*self.NAV_REWARDS, timeout=5)
            )
        except:
            return False

    def get_page_source(self):
        """Get page source for debugging"""
        return self.driver.page_source
