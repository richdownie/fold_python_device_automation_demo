"""
Pytest configuration and fixtures for Appium tests
"""

import pytest
import os
import sys
from datetime import datetime
from appium import webdriver
from appium.options.ios import XCUITestOptions
from appium.options.android import UiAutomator2Options

# Add the appium_tests directory to Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from config.ios_config import iOSConfig
from config.android_config import AndroidConfig


def pytest_addoption(parser):
    """Add command-line options for platform selection"""
    parser.addoption(
        "--platform",
        action="store",
        default="ios",
        help="Platform to test: ios or android"
    )


@pytest.fixture(scope="function")
def driver(request):
    """
    Fixture to initialize and quit Appium driver for each test
    """
    platform = request.config.getoption("--platform").lower()

    if platform == "android":
        # Create UiAutomator2 options for Android
        options = UiAutomator2Options()
        options.load_capabilities(AndroidConfig.get_capabilities())
        config = AndroidConfig
    else:
        # Create XCUITest options for iOS
        options = XCUITestOptions()
        options.load_capabilities(iOSConfig.get_capabilities())
        config = iOSConfig

    # Initialize driver
    appium_driver = webdriver.Remote(
        config.APPIUM_SERVER,
        options=options
    )

    # Set implicit wait
    appium_driver.implicitly_wait(config.IMPLICIT_WAIT)

    yield appium_driver

    # Teardown - quit driver
    appium_driver.quit()


@pytest.fixture(scope="class")
def class_driver(request):
    """
    Fixture to initialize and quit Appium driver once per test class.
    Use this when you want to reset the app between tests without
    creating a new driver session each time.
    """
    platform = request.config.getoption("--platform").lower()

    if platform == "android":
        # Create UiAutomator2 options for Android
        options = UiAutomator2Options()
        options.load_capabilities(AndroidConfig.get_capabilities())
        config = AndroidConfig
    else:
        # Create XCUITest options for iOS
        options = XCUITestOptions()
        options.load_capabilities(iOSConfig.get_capabilities())
        config = iOSConfig

    # Initialize driver
    appium_driver = webdriver.Remote(
        config.APPIUM_SERVER,
        options=options
    )

    # Set implicit wait
    appium_driver.implicitly_wait(config.IMPLICIT_WAIT)

    yield appium_driver

    # Teardown - quit driver
    appium_driver.quit()


@pytest.fixture(scope="function")
def driver_no_reset(request):
    """
    Fixture for driver that doesn't reset app state
    Useful for testing app continuity
    """
    platform = request.config.getoption("--platform").lower()

    if platform == "android":
        config = AndroidConfig
        capabilities = config.get_capabilities()
        capabilities["noReset"] = True
        capabilities["fullReset"] = False
        options = UiAutomator2Options()
        options.load_capabilities(capabilities)
    else:
        config = iOSConfig
        capabilities = config.get_capabilities()
        capabilities["noReset"] = True
        capabilities["fullReset"] = False
        options = XCUITestOptions()
        options.load_capabilities(capabilities)

    appium_driver = webdriver.Remote(
        config.APPIUM_SERVER,
        options=options
    )

    appium_driver.implicitly_wait(config.IMPLICIT_WAIT)

    yield appium_driver

    appium_driver.quit()


@pytest.fixture(scope="function", autouse=True)
def take_screenshot_on_failure(request, driver):
    """
    Automatically take screenshot on test failure
    """
    yield

    if request.node.rep_call.failed:
        platform = request.config.getoption("--platform").lower()
        config = AndroidConfig if platform == "android" else iOSConfig

        # Create screenshots directory if it doesn't exist
        screenshot_dir = config.SCREENSHOT_PATH
        os.makedirs(screenshot_dir, exist_ok=True)

        # Generate screenshot filename
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        test_name = request.node.name
        screenshot_path = os.path.join(
            screenshot_dir,
            f"{test_name}_{timestamp}.png"
        )

        # Take screenshot
        driver.save_screenshot(screenshot_path)
        print(f"\nScreenshot saved: {screenshot_path}")


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """
    Hook to make test results available to fixtures
    """
    outcome = yield
    rep = outcome.get_result()
    setattr(item, f"rep_{rep.when}", rep)
