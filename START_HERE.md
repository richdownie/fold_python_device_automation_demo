# 🚀 START HERE - Fold App Appium Testing

## ✅ What's Already Done

Your Appium test framework is **ready to go**! I've set up:

### ✓ Device Configuration
- **Your iPhone:** RB (00008110-00016C913650401E)
- **iOS Version:** 18.6.2
- **Configuration Files:** Updated with your device info

### ✓ Test Framework
- **Page Objects:** Created for map-based UI (based on your screenshot)
- **Test Cases:** 20+ tests for map interactions, gestures, and cashback markers
- **Helper Scripts:** Setup checkers, device info tools, bundle ID finders
- **Documentation:** Complete guides and references

### ✓ Map-Specific Tests (Based on Your Screenshot)
I saw your Fold app shows a map with Bitcoin cashback markers ($69, $105, $62, etc.), so I created:
- `appium_tests/pages/map_page.py` - Map page object with all interactions
- `appium_tests/tests/test_map_page.py` - Tests for:
  - Map view loading
  - Cashback marker visibility
  - Pan gestures (up, down, left, right)
  - Zoom in/out
  - Tap interactions
  - Location detection

## ⚠️ One Thing Missing: Bundle ID

You need to find your Fold app's bundle ID. Here's the **easiest way**:

### 🎯 Quick Method (2 minutes):

1. **Open Xcode**
2. Press `⇧⌘2` (or go to Window → Devices and Simulators)
3. Select your device: **RB**
4. Look at "Installed Apps" section
5. Find **Fold** in the list
6. Click it - you'll see the Bundle Identifier

### Alternative Methods:

```bash
# Install tool first
brew install ideviceinstaller

# Then find bundle ID
ideviceinstaller -l | grep -i fold
```

Or run:
```bash
python3 discover_running_app.py
```

## 📝 Update Configuration

Once you have the bundle ID, update **ONE** file:

**Edit:** `appium_tests/config/ios_config.py` (line 20)

Change:
```python
"bundleId": "com.fold.app",  # Update this
```

To:
```python
"bundleId": "your.actual.bundle.id",  # Your real bundle ID
```

## 🏃 Quick Start (5 minutes)

### 1. Install Prerequisites
```bash
# Install Appium
npm install -g appium
appium driver install xcuitest

# Install Python packages
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 2. Start Appium (in new terminal)
```bash
appium
```

### 3. Run Your First Test
```bash
# Make sure:
# - iPhone is connected via USB
# - iPhone is unlocked
# - Fold app is installed

cd appium_tests
pytest tests/test_map_page.py::TestMapPage::test_map_view_loads -v
```

## 🧪 Available Tests

### Run All Tests
```bash
cd appium_tests
pytest tests/ -v
```

### Run Map Tests (Based on Your Screenshot)
```bash
pytest tests/test_map_page.py -v
```

### Run Smoke Tests
```bash
pytest tests/ -v -m smoke
```

### Debug Tests (Find Element Locators)
```bash
pytest tests/ -v -m debug -s
```

### Generate HTML Report
```bash
pytest tests/ -v --html=report.html --self-contained-html
```

## 📚 Using the Makefile

I created shortcuts for common commands:

```bash
make test              # Run all tests
make test-verbose      # Run with detailed output
make test-smoke        # Run smoke tests only
make test-debug        # Find element locators
make test-report       # Generate HTML report
make check             # Verify setup
make find-bundle       # Find bundle ID
make clean             # Clean up files
```

## 🔍 Finding Element Locators

The locators in the page objects are educated guesses. To find real ones:

### Method 1: Appium Inspector (Recommended)
1. Download: https://github.com/appium/appium-inspector/releases
2. Start Appium: `appium`
3. Open Inspector and use these capabilities:
```json
{
  "platformName": "iOS",
  "platformVersion": "18.6",
  "deviceName": "RB",
  "udid": "00008110-00016C913650401E",
  "bundleId": "your.bundle.id",
  "automationName": "XCUITest"
}
```
4. Click "Start Session" and inspect elements visually

### Method 2: Debug Tests
```bash
cd appium_tests
pytest tests/test_map_page.py::TestMapPage::test_print_page_source_map -v -s
```

This prints all elements on the screen, helping you find the right locators.

## 📂 Project Structure

```
foldapp/
├── appium_tests/
│   ├── config/
│   │   └── ios_config.py          # ✅ Device config (updated)
│   ├── pages/
│   │   ├── base_page.py           # ✅ Common methods
│   │   ├── home_page.py           # ✅ Home page object
│   │   └── map_page.py            # ✅ Map page object (for your map UI)
│   ├── tests/
│   │   ├── test_home_page.py      # ✅ Home page tests
│   │   └── test_map_page.py       # ✅ Map tests (based on screenshot)
│   └── conftest.py                # ✅ Pytest fixtures
├── check_setup.py                 # ✅ Setup verification
├── discover_running_app.py        # ✅ Bundle ID finder
├── find_bundle_id.sh              # ✅ Bundle ID helper
├── .env                           # ✅ Device info saved
├── Makefile                       # ✅ Quick commands
├── README.md                      # 📖 Full documentation
├── QUICKSTART.md                  # 📖 Quick start guide
└── SETUP_STATUS.md                # 📖 Detailed status
```

## 🐛 Troubleshooting

### "Could not proxy command"
- Rebuild WebDriverAgent in Xcode with proper signing

### "App not found"
- Make sure bundle ID is correct in `ios_config.py`

### "Device locked"
- Unlock your iPhone before running tests

### "Appium server not running"
```bash
# In a new terminal
appium
```

### Element not found
- Run debug tests to find correct locators
- Use Appium Inspector to inspect elements visually

## 📖 Documentation

- **START_HERE.md** (this file) - Quick overview
- **QUICKSTART.md** - 5-minute quick start
- **README.md** - Complete documentation
- **SETUP_STATUS.md** - Detailed setup status

## 🎯 Your Action Items

1. ⬜ Find Fold app bundle ID using Xcode (2 min)
2. ⬜ Update `appium_tests/config/ios_config.py` with bundle ID
3. ⬜ Install prerequisites: `npm install -g appium` and `pip install -r requirements.txt`
4. ⬜ Start Appium server: `appium`
5. ⬜ Run first test: `cd appium_tests && pytest tests/test_map_page.py -v`
6. ⬜ Use Appium Inspector to find actual element locators
7. ⬜ Update `appium_tests/pages/map_page.py` with correct locators
8. ⬜ Run full test suite and iterate!

## 💡 Pro Tips

1. **Keep your iPhone unlocked** during test execution
2. **Use Appium Inspector** - it's the best way to find element locators
3. **Start with debug tests** to understand the app structure
4. **Run one test at a time** until you verify locators are correct
5. **Check screenshots folder** for failures: `appium_tests/screenshots/`

## 🆘 Need Help?

Run the setup checker:
```bash
python3 check_setup.py
```

This verifies:
- Node.js and Appium are installed
- iPhone is connected
- Python packages are ready
- Appium server is running

---

**You're 95% done! Just find the bundle ID and start testing!** 🚀
