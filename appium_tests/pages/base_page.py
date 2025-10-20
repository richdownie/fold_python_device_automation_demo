"""
Base Page Object Model
Contains common methods used across all pages
"""

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from appium.webdriver.common.appiumby import AppiumBy


class BasePage:
    """Base class for all page objects"""

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

    def find_element(self, locator_type, locator_value):
        """Find an element with implicit wait"""
        try:
            return self.driver.find_element(locator_type, locator_value)
        except NoSuchElementException:
            raise NoSuchElementException(
                f"Element not found: {locator_type}={locator_value}"
            )

    def find_elements(self, locator_type, locator_value):
        """Find multiple elements"""
        return self.driver.find_elements(locator_type, locator_value)

    def wait_for_element(self, locator_type, locator_value, timeout=20):
        """Wait for element to be present"""
        wait = WebDriverWait(self.driver, timeout)
        return wait.until(
            EC.presence_of_element_located((locator_type, locator_value))
        )

    def wait_for_element_clickable(self, locator_type, locator_value, timeout=20):
        """Wait for element to be clickable"""
        wait = WebDriverWait(self.driver, timeout)
        return wait.until(
            EC.element_to_be_clickable((locator_type, locator_value))
        )

    def click(self, locator_type, locator_value):
        """Click an element"""
        element = self.wait_for_element_clickable(locator_type, locator_value)
        element.click()

    def send_keys(self, locator_type, locator_value, text):
        """Send keys to an element"""
        element = self.wait_for_element(locator_type, locator_value)
        element.clear()
        element.send_keys(text)

    def get_text(self, locator_type, locator_value):
        """Get text from an element"""
        element = self.wait_for_element(locator_type, locator_value)
        return element.text

    def is_element_present(self, locator_type, locator_value, timeout=5):
        """Check if element is present"""
        try:
            wait = WebDriverWait(self.driver, timeout)
            wait.until(EC.presence_of_element_located((locator_type, locator_value)))
            return True
        except TimeoutException:
            return False

    def is_element_visible(self, locator_type, locator_value, timeout=5):
        """Check if element is visible"""
        try:
            wait = WebDriverWait(self.driver, timeout)
            wait.until(EC.visibility_of_element_located((locator_type, locator_value)))
            return True
        except TimeoutException:
            return False

    def scroll_to_element(self, element):
        """Scroll to element using JavaScript"""
        self.driver.execute_script("mobile: scroll", {"direction": "down", "element": element})

    def swipe_up(self):
        """Swipe up on the screen"""
        size = self.driver.get_window_size()
        start_x = size["width"] / 2
        start_y = size["height"] * 0.8
        end_y = size["height"] * 0.2
        self.driver.swipe(start_x, start_y, start_x, end_y, 800)

    def swipe_down(self):
        """Swipe down on the screen"""
        size = self.driver.get_window_size()
        start_x = size["width"] / 2
        start_y = size["height"] * 0.2
        end_y = size["height"] * 0.8
        self.driver.swipe(start_x, start_y, start_x, end_y, 800)

    def swipe_left(self):
        """Swipe left on the screen"""
        size = self.driver.get_window_size()
        start_x = size["width"] * 0.8
        end_x = size["width"] * 0.2
        y = size["height"] / 2
        self.driver.swipe(start_x, y, end_x, y, 800)

    def swipe_right(self):
        """Swipe right on the screen"""
        size = self.driver.get_window_size()
        start_x = size["width"] * 0.2
        end_x = size["width"] * 0.8
        y = size["height"] / 2
        self.driver.swipe(start_x, y, end_x, y, 800)

    def tap_by_coordinates(self, x, y):
        """Tap at specific coordinates"""
        self.driver.tap([(x, y)])

    def hide_keyboard(self):
        """Hide the keyboard"""
        try:
            self.driver.hide_keyboard()
        except:
            pass

    def get_current_package(self):
        """Get current app bundle ID"""
        return self.driver.current_package

    def background_app(self, seconds):
        """Send app to background for specified seconds"""
        self.driver.background_app(seconds)

    def take_screenshot(self, filename):
        """Take a screenshot"""
        self.driver.save_screenshot(filename)
