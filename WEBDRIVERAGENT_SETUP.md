# WebDriverAgent Setup for iOS Device Testing

## 🎯 Current Issue

You're seeing this error:
```
xcodebuild failed with code 65
Unable to launch WebDriverAgent
```

This is **normal** for first-time real device testing. WebDriverAgent needs to be signed with your Apple ID.

## ✅ I Just Opened Xcode for You

WebDriverAgent should now be open in Xcode. Follow these steps:

## 📋 Setup Steps (5 minutes)

### Step 1: Configure WebDriverAgentRunner

1. **In Xcode's left sidebar**, select **WebDriverAgentRunner** (under TARGETS)

2. **Click the "Signing & Capabilities" tab** (top of main window)

3. **Check "Automatically manage signing"**

4. **Select your Team:**
   - If you see a Personal Team, select it
   - If no team is available:
     - Click "Add an Account..."
     - Sign in with your Apple ID (free, no paid account needed)
     - Select your Personal Team

5. **Change Bundle Identifier** to something unique:
   ```
   Change: com.facebook.WebDriverAgentRunner
   To:     com.rb.WebDriverAgentRunner
   ```
   (Or use any unique name like `com.yourname.WebDriverAgentRunner`)

### Step 2: Configure WebDriverAgentLib

1. **Select WebDriverAgentLib** target (same sidebar)
2. **Do the same steps:**
   - Enable "Automatically manage signing"
   - Select your Team
   - Change Bundle Identifier: `com.rb.WebDriverAgentLib`

### Step 3: Select Your Device

1. **At the top of Xcode**, click the device selector (next to the scheme)
2. **Select your device: "RB"** (your iPhone)

### Step 4: Build the Project

1. **Press ⌘+B** (or Product → Build from menu)
2. **Wait for build to complete** (about 30-60 seconds)
3. **Look for "Build Succeeded"** message

### Step 5: Trust Developer on iPhone

On your iPhone:
1. Go to **Settings → General → VPN & Device Management**
2. Under "Developer App", tap your Apple ID
3. Tap **"Trust"** and confirm

## ✅ After Setup

Once WebDriverAgent is built and trusted, run your test again:

```bash
cd appium_tests
source ../venv/bin/activate
pytest tests/test_home_page.py::TestHomePage::test_app_launches_successfully -v
```

## 🔧 Troubleshooting

### "No signing certificate found"
- Make sure you're signed in with your Apple ID in Xcode
- Xcode → Settings → Accounts → Add Apple ID

### "Provisioning profile doesn't match"
- Make sure Bundle ID is unique (not com.facebook.*)
- Try: com.yourname.WebDriverAgentRunner

### "Build failed with code 65"
- Check that your iPhone is unlocked
- Make sure your iPhone trusts your Mac
- Verify iOS version in capabilities matches your device

### "Developer Mode not enabled" (iOS 16+)
On your iPhone:
1. Settings → Privacy & Security → Developer Mode
2. Enable Developer Mode
3. Restart iPhone
4. Confirm when prompted

## 📚 Official Guide

For more details, see:
https://appium.github.io/appium-xcuitest-driver/latest/preparation/real-device-config/

## 🎯 Quick Checklist

Before running tests:
- ☐ WebDriverAgent built successfully in Xcode
- ☐ Developer trusted on iPhone
- ☐ iPhone unlocked
- ☐ Fold app installed and open
- ☐ Appium server running

## 🔄 If You Need to Rebuild

If you ever need to rebuild WebDriverAgent:

```bash
# Open in Xcode
open "/Users/rb/.appium/node_modules/appium-xcuitest-driver/node_modules/appium-webdriveragent/WebDriverAgent.xcodeproj"

# Then build with ⌘+B
```

---

**Once setup is complete, you'll never need to do this again!** 🚀
