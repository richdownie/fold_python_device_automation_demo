# Fold App - Appium iOS Automation Tests

Automated test suite for the Fold iOS app using Appium and Python.

## Prerequisites

### 1. Install Homebrew (if not already installed)
```bash
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
```

### 2. Install Node.js and npm
```bash
brew install node
```

### 3. Install Appium
```bash
npm install -g appium
```

### 4. Install Appium XCUITest Driver
```bash
appium driver install xcuitest
```

### 5. Install Appium Doctor (optional but recommended)
```bash
npm install -g appium-doctor
```

### 6. Install Xcode Command Line Tools
```bash
xcode-select --install
```

### 7. Install libimobiledevice (for real device testing)
```bash
brew install libimobiledevice
brew install ideviceinstaller
brew install ios-deploy
```

### 8. Install Python 3.8+
```bash
brew install python3
```

### 9. Install Appium Inspector (for finding element locators)
Download from: https://github.com/appium/appium-inspector/releases

## Setup

### 1. Clone and Navigate to Project
```bash
cd /Users/rb/code/foldapp
```

### 2. Create Virtual Environment
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Python Dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure iOS Device

#### Find Your Device UDID
```bash
xcrun xctrace list devices
```

Or use:
```bash
idevice_id -l
```

#### Get Device Information
```bash
ideviceinfo | grep ProductVersion  # iOS version
ideviceinfo | grep DeviceName      # Device name
```

### 5. Update Configuration

Edit `appium_tests/config/ios_config.py`:

```python
CAPABILITIES = {
    "platformName": "iOS",
    "platformVersion": "17.0",  # Update to your iOS version
    "deviceName": "iPhone 13 Pro",  # Your device name
    "udid": "your-device-udid-here",  # Your device UDID
    "bundleId": "com.fold.app",  # Update with actual Fold app bundle ID
    # ... other settings
}
```

#### Find Fold App Bundle ID

1. Connect your iPhone to your Mac
2. Open Xcode > Window > Devices and Simulators
3. Select your device
4. Find the Fold app in the installed apps list
5. Click the gear icon and select "Show Container"
6. Or use:
```bash
ideviceinstaller -l | grep -i fold
```

### 6. Configure WebDriverAgent for Real Device Testing

#### Option A: Using Xcode
1. Open WebDriverAgentRunner in Xcode:
```bash
open $(npm root -g)/appium/node_modules/appium-xcuitest-driver/node_modules/appium-webdriveragent/WebDriverAgent.xcodeproj
```

2. Select WebDriverAgentRunner target
3. Set your Apple Team ID in Signing & Capabilities
4. Change Bundle Identifier to something unique (e.g., `com.yourname.WebDriverAgentRunner`)
5. Build the project (⌘+B)

#### Option B: Automatic (requires paid Apple Developer account)
Add to `ios_config.py`:
```python
"xcodeOrgId": "YOUR_TEAM_ID",  # Found in Apple Developer account
"xcodeSigningId": "iPhone Developer",
"updatedWDABundleId": "com.yourname.WebDriverAgentRunner",
```

## Running Tests

### 1. Start Appium Server

In a new terminal window:
```bash
appium
```

Or with logging:
```bash
appium --log-level debug --log appium.log
```

### 2. Connect iPhone 13 Pro
- Connect your iPhone 13 Pro via USB
- Unlock the device
- Trust the computer if prompted
- Open the Fold app

### 3. Run Tests

Run all tests:
```bash
cd appium_tests
pytest tests/ -v
```

Run specific test file:
```bash
pytest tests/test_home_page.py -v
```

Run specific test:
```bash
pytest tests/test_home_page.py::TestHomePage::test_app_launches_successfully -v
```

Run with HTML report:
```bash
pytest tests/ -v --html=report.html --self-contained-html
```

Run tests in parallel:
```bash
pytest tests/ -v -n 2
```

Run debug tests only (for finding element locators):
```bash
pytest tests/ -v -m debug
```

### 4. Verify Setup

Run Appium Doctor to check your setup:
```bash
appium-doctor --ios
```

## Project Structure

```
foldapp/
├── appium_tests/
│   ├── __init__.py
│   ├── conftest.py              # Pytest fixtures and configuration
│   ├── config/
│   │   ├── __init__.py
│   │   └── ios_config.py        # iOS device and app configuration
│   ├── pages/
│   │   ├── __init__.py
│   │   ├── base_page.py         # Base page object with common methods
│   │   └── home_page.py         # Home page object model
│   ├── tests/
│   │   ├── __init__.py
│   │   └── test_home_page.py    # Home page test cases
│   ├── utils/
│   │   ├── __init__.py
│   │   └── helpers.py           # Utility functions
│   └── screenshots/             # Auto-generated on test failure
├── requirements.txt
└── README.md
```

## Finding Element Locators

### Method 1: Using Appium Inspector

1. Start Appium server
2. Open Appium Inspector
3. Enter capabilities:
   - Remote Host: `localhost`
   - Remote Port: `4723`
   - Remote Path: `/`
4. Add your device capabilities (copy from `ios_config.py`)
5. Click "Start Session"
6. Inspect elements visually

### Method 2: Using Debug Tests

Run the debug test to print page source:
```bash
pytest tests/test_home_page.py::TestHomePage::test_print_page_source -v -s
```

Or list all elements:
```bash
pytest tests/test_home_page.py::TestHomePage::test_list_all_elements -v -s
```

## Troubleshooting

### Issue: "Could not proxy command to remote server"
**Solution:** Rebuild WebDriverAgent with proper signing in Xcode

### Issue: "App with bundle id 'com.fold.app' not found"
**Solution:** Verify bundle ID using `ideviceinstaller -l` and update in `ios_config.py`

### Issue: "Device is locked"
**Solution:** Unlock your iPhone before running tests

### Issue: "Trust this computer?"
**Solution:** Accept the trust dialog on your iPhone

### Issue: "xcodebuild failed with code 65"
**Solution:** Open WebDriverAgent in Xcode and fix signing issues

### Issue: Tests are slow
**Solution:**
- Reduce implicit/explicit wait times in `ios_config.py`
- Use `noReset: True` to avoid app reinstallation
- Run tests in parallel with pytest-xdist

### Issue: Element not found
**Solution:**
- Run debug tests to inspect page source
- Use Appium Inspector to find correct locators
- Try different locator strategies (accessibility ID, XPath, predicate)
- Add explicit waits

## Best Practices

1. **Use Page Object Model**: Keep tests maintainable by separating page logic from test logic
2. **Use Explicit Waits**: Avoid `time.sleep()`, use WebDriverWait instead
3. **Take Screenshots**: Automatically taken on test failure (see `conftest.py`)
4. **Keep Tests Independent**: Each test should be able to run standalone
5. **Use Fixtures**: Leverage pytest fixtures for setup/teardown
6. **Name Tests Clearly**: Use descriptive test names that explain what is being tested
7. **Tag Tests**: Use pytest markers (`@pytest.mark.smoke`, `@pytest.mark.regression`, etc.)

## Continuous Integration

To run these tests in CI/CD:

1. Use macOS runners (GitHub Actions, CircleCI, etc.)
2. Install dependencies in CI pipeline
3. Use simulator instead of real device
4. Store test reports as artifacts

Example GitHub Actions snippet:
```yaml
- name: Run Appium Tests
  run: |
    npm install -g appium
    appium driver install xcuitest
    pip install -r requirements.txt
    appium &
    sleep 5
    pytest appium_tests/tests/ -v --html=report.html
```

## Additional Resources

- [Appium Documentation](http://appium.io/docs/en/latest/)
- [Appium Python Client](https://github.com/appium/python-client)
- [XCUITest Driver Documentation](https://appium.io/docs/en/latest/drivers/ios-xcuitest/)
- [Pytest Documentation](https://docs.pytest.org/)

## Support

For issues or questions:
1. Check Appium logs: `appium.log`
2. Run `appium-doctor --ios` to verify setup
3. Check iOS device logs: Console app on Mac
