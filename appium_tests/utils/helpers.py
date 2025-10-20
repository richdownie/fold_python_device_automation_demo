"""
Utility functions and helpers for Appium tests
"""

import time
import subprocess
from typing import Optional


def get_device_udid() -> Optional[str]:
    """
    Get connected iOS device UDID
    Returns the UDID of the first connected device
    """
    try:
        result = subprocess.run(
            ["xcrun", "xctrace", "list", "devices"],
            capture_output=True,
            text=True,
            timeout=10
        )
        output = result.stdout
        lines = output.split('\n')

        for line in lines:
            # Look for real device (has UDID in parentheses)
            if '(' in line and ')' in line and 'Simulator' not in line:
                # Extract UDID from line
                start = line.find('(') + 1
                end = line.find(')')
                udid = line[start:end]
                if len(udid) == 40 or len(udid) == 25:  # UDID length
                    return udid
        return None
    except Exception as e:
        print(f"Error getting device UDID: {e}")
        return None


def get_device_name() -> Optional[str]:
    """Get connected iOS device name"""
    try:
        result = subprocess.run(
            ["xcrun", "xctrace", "list", "devices"],
            capture_output=True,
            text=True,
            timeout=10
        )
        output = result.stdout
        lines = output.split('\n')

        for line in lines:
            if '(' in line and ')' in line and 'Simulator' not in line:
                device_name = line.split('(')[0].strip()
                return device_name
        return None
    except Exception as e:
        print(f"Error getting device name: {e}")
        return None


def get_ios_version() -> Optional[str]:
    """Get iOS version of connected device"""
    try:
        result = subprocess.run(
            ["ideviceinfo", "-k", "ProductVersion"],
            capture_output=True,
            text=True,
            timeout=10
        )
        return result.stdout.strip()
    except Exception as e:
        print(f"Error getting iOS version: {e}")
        return None


def wait_for_condition(condition_func, timeout=30, poll_interval=1):
    """
    Wait for a condition to be true

    Args:
        condition_func: Function that returns True when condition is met
        timeout: Maximum time to wait in seconds
        poll_interval: Time between checks in seconds

    Returns:
        True if condition met, False if timeout
    """
    start_time = time.time()
    while time.time() - start_time < timeout:
        if condition_func():
            return True
        time.sleep(poll_interval)
    return False


def retry_on_exception(func, max_retries=3, delay=1):
    """
    Retry a function on exception

    Args:
        func: Function to retry
        max_retries: Maximum number of retries
        delay: Delay between retries in seconds

    Returns:
        Function result or raises last exception
    """
    last_exception = None
    for attempt in range(max_retries):
        try:
            return func()
        except Exception as e:
            last_exception = e
            if attempt < max_retries - 1:
                time.sleep(delay)
                continue
            else:
                raise last_exception


def is_appium_running() -> bool:
    """Check if Appium server is running"""
    try:
        result = subprocess.run(
            ["curl", "-s", "http://localhost:4723/status"],
            capture_output=True,
            timeout=5
        )
        return result.returncode == 0
    except:
        return False


def start_appium_server():
    """Start Appium server in background"""
    try:
        subprocess.Popen(
            ["appium"],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL
        )
        # Wait for server to start
        time.sleep(5)
        return True
    except Exception as e:
        print(f"Error starting Appium server: {e}")
        return False


def stop_appium_server():
    """Stop Appium server"""
    try:
        subprocess.run(["pkill", "-f", "appium"], timeout=5)
        return True
    except Exception as e:
        print(f"Error stopping Appium server: {e}")
        return False
