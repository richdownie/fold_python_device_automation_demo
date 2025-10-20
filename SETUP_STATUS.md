# Setup Status for Fold App Appium Tests

## ✅ Completed Setup

### Device Configuration
- **Device Name:** RB
- **iOS Version:** 18.6.2
- **UDID:** 00008110-00016C913650401E
- **Status:** Connected and detected

### Files Created
- ✅ Test framework structure (`appium_tests/`)
- ✅ Configuration files updated with your device info
- ✅ Page object models (base_page.py, home_page.py)
- ✅ Sample test cases (test_home_page.py)
- ✅ Helper scripts (check_setup.py, get_device_info.py, find_bundle_id.sh)
- ✅ .env file with device configuration
- ✅ Makefile for common commands

### Configuration Files Updated
- `appium_tests/config/ios_config.py` - Updated with your device UDID, name, and iOS version
- `.env` - Created with your device information

## ⚠️ Pending: Find Fold App Bundle ID

You need to find the actual bundle ID for your Fold app and update the configuration.

### Quick Methods to Find Bundle ID:

#### Option 1: Install ideviceinstaller (Recommended)
```bash
brew install ideviceinstaller
ideviceinstaller -l | grep -i fold
```

#### Option 2: Use Xcode (Easiest)
1. Open Xcode
2. Window → Devices and Simulators (⇧⌘2)
3. Select your device "RB"
4. Find Fold app in the Installed Apps list
5. The bundle ID will be shown in the details

#### Option 3: Use the helper script
```bash
./find_bundle_id.sh
```

### Once You Have the Bundle ID:

Update `appium_tests/config/ios_config.py`:
```python
"bundleId": "your.actual.bundle.id",  # Replace with actual bundle ID
```

## 📋 Next Steps

### 1. Install Prerequisites (if not already done)
```bash
# Install Node.js and Appium
npm install -g appium
appium driver install xcuitest

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install Python packages
pip install -r requirements.txt
```

### 2. Find and Update Bundle ID
Run one of the methods above to find your Fold app bundle ID, then update the configuration.

### 3. Verify Setup
```bash
python3 check_setup.py
```

### 4. Start Appium Server (in a new terminal)
```bash
appium
```

### 5. Run Your First Test
```bash
# Make sure your iPhone is:
# - Connected via USB
# - Unlocked
# - Has the Fold app installed

cd appium_tests
pytest tests/test_home_page.py::TestHomePage::test_app_launches_successfully -v
```

### 6. Find Element Locators
The element locators in `home_page.py` are placeholders. Run debug tests to find actual locators:
```bash
cd appium_tests
pytest tests/ -v -m debug -s
```

Or use Appium Inspector:
1. Start Appium server
2. Open Appium Inspector
3. Use these capabilities:
   - Remote Host: `localhost`
   - Remote Port: `4723`
   - platformName: `iOS`
   - platformVersion: `18.6`
   - deviceName: `RB`
   - udid: `00008110-00016C913650401E`
   - bundleId: `your.bundle.id`
   - automationName: `XCUITest`

### 7. Update Page Objects
Update `appium_tests/pages/home_page.py` with the actual element locators you find.

## 🔧 Useful Commands

```bash
# Check setup
make check

# Find bundle ID
./find_bundle_id.sh

# Run all tests
make test

# Run with verbose output
make test-verbose

# Run debug tests to find locators
make test-debug

# Generate HTML report
make test-report

# Clean up
make clean
```

## 📚 Documentation

- **Quick Start:** See `QUICKSTART.md`
- **Full Documentation:** See `README.md`
- **Configuration:** `appium_tests/config/ios_config.py`

## ❓ Troubleshooting

If you encounter issues:
1. Make sure your iPhone is unlocked
2. Trust the computer if prompted
3. Verify Appium server is running: `curl http://localhost:4723/status`
4. Run setup check: `python3 check_setup.py`
5. Check the detailed README.md for common issues

## 🎯 Current Status Summary

| Item | Status | Action Needed |
|------|--------|---------------|
| Device Connected | ✅ Yes | None |
| Device Info Retrieved | ✅ Yes | None |
| Configuration Updated | ✅ Yes | None |
| Test Framework Created | ✅ Yes | None |
| Bundle ID Found | ⚠️ Pending | Find using Xcode or ideviceinstaller |
| Appium Installed | ❓ Unknown | Run: `npm install -g appium` |
| Python Packages Installed | ❓ Unknown | Run: `pip install -r requirements.txt` |
| Element Locators Updated | ⚠️ Pending | Use Appium Inspector to find real locators |

---

**You're almost ready to start testing! Just find the bundle ID and install the prerequisites.**
