# ⚡ Quick Setup Steps - Do This Now!

## 🚨 Current Issue: WebDriverAgent Not Signed

You're seeing: `xcodebuild failed with code 65`

**This means:** WebDriverAgent needs your Apple ID signature (one-time setup)

---

## ✅ 3-Minute Fix

### 1. Open WebDriverAgent in Xcode

```bash
open "/Users/rb/.appium/node_modules/appium-xcuitest-driver/node_modules/appium-webdriveragent/WebDriverAgent.xcodeproj"
```

### 2. In Xcode - Configure WebDriverAgentRunner

**Left sidebar → Select "WebDriverAgentRunner" target**

Then in the main window:

1. Click **"Signing & Capabilities"** tab
2. ✅ Check **"Automatically manage signing"**
3. Under **Team**: Select your Apple ID (or add it via Xcode → Settings → Accounts)
4. Under **Bundle Identifier**, change:
   ```
   FROM: com.facebook.WebDriverAgentRunner
   TO:   com.rb.WebDriverAgentRunner
   ```

### 3. Repeat for WebDriverAgentLib

**Left sidebar → Select "WebDriverAgentLib" target**

Repeat the same steps:
- ✅ Automatically manage signing
- Select Team
- Change Bundle ID to: `com.rb.WebDriverAgentLib`

### 4. Build It

1. **Top of Xcode**: Select device **"RB"** (your iPhone)
2. Press **⌘+B** to build
3. Wait for **"Build Succeeded"**

### 5. Trust on iPhone

**On your iPhone:**
```
Settings → General → VPN & Device Management
→ Tap your Apple ID under "Developer App"
→ Tap "Trust"
```

---

## ✅ Then Run Test

**Correct command** (use pytest, not python3):

```bash
cd appium_tests
source ../venv/bin/activate
pytest tests/test_home_page.py::TestHomePage::test_app_launches_successfully -v
```

---

## 📝 Quick Checklist

Before running tests:
- ☐ WebDriverAgent signed in Xcode (**DO THIS NOW**)
- ☐ Built successfully (⌘+B in Xcode)
- ☐ Developer trusted on iPhone
- ☐ iPhone unlocked
- ☐ Appium server running
- ☐ Fold app open on iPhone

---

## 🔧 Common Issues

### "No Team available"
→ Xcode → Settings (⌘,) → Accounts → Add Apple ID (free account works!)

### "Bundle ID already exists"
→ Change to something unique: `com.yourname.WebDriverAgentRunner`

### Still getting code 65?
→ Make sure you changed BOTH targets: WebDriverAgentRunner AND WebDriverAgentLib

---

## 💡 Remember

- You only do this **ONCE**
- After setup, tests run automatically
- Free Apple ID is fine (no paid developer account needed)

---

**Complete the Xcode steps above, then run the test command!** 🚀
