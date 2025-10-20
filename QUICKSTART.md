# Quick Start Guide - Appium Tests for Fold App

## 5-Minute Setup

### 1. Install Prerequisites (First Time Only)

```bash
# Install Appium
npm install -g appium

# Install XCUITest driver
appium driver install xcuitest

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install Python dependencies
pip install -r requirements.txt
```

### 2. Configure Your Device

Find your device UDID:
```bash
xcrun xctrace list devices
```

Find Fold app bundle ID:
```bash
ideviceinstaller -l | grep -i fold
```

Update `appium_tests/config/ios_config.py`:
- Replace `udid: "auto"` with your device UDID
- Replace `bundleId: "com.fold.app"` with actual bundle ID
- Update `platformVersion` to your iOS version (e.g., "17.0")

### 3. Start Appium Server

In a new terminal:
```bash
appium
```

### 4. Run Setup Check

```bash
python3 check_setup.py
```

This will verify your setup is correct.

### 5. Run Tests

```bash
cd appium_tests
pytest tests/test_home_page.py -v
```

## Common Commands

### Run all tests:
```bash
cd appium_tests
pytest tests/ -v
```

### Run specific test:
```bash
pytest tests/test_home_page.py::TestHomePage::test_app_launches_successfully -v
```

### Run with HTML report:
```bash
pytest tests/ -v --html=report.html --self-contained-html
```

### Find element locators (debug):
```bash
pytest tests/test_home_page.py::TestHomePage::test_print_page_source -v -s
```

## Troubleshooting Quick Fixes

### "Could not proxy command"
```bash
# Rebuild WebDriverAgent in Xcode
open $(npm root -g)/appium/node_modules/appium-xcuitest-driver/node_modules/appium-webdriveragent/WebDriverAgent.xcodeproj
```

### "App not found"
```bash
# List installed apps and find correct bundle ID
ideviceinstaller -l | grep -i fold
```

### "Appium server not running"
```bash
# Start Appium in new terminal
appium
```

### "Device locked"
- Unlock your iPhone
- Keep screen on during test execution

## Next Steps

1. Update element locators in `appium_tests/pages/home_page.py` using Appium Inspector
2. Add more test cases to `appium_tests/tests/test_home_page.py`
3. Create new page objects for other screens in your app
4. Run tests regularly to catch regressions

For detailed documentation, see [README.md](README.md)
