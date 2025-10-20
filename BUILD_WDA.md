# 🔧 Build WebDriverAgent - Step by Step

## 🚨 Current Error
```
xcodebuild failed with code 65
Unable to launch WebDriverAgent
```

## ✅ Solution: Sign and Build WebDriverAgent

This is a **required one-time setup** for iOS real device testing.

---

## 📋 Step-by-Step Instructions

### Step 1: Open WebDriverAgent Project

**Copy and run this command:**
```bash
open "/Users/rb/.appium/node_modules/appium-xcuitest-driver/node_modules/appium-webdriveragent/WebDriverAgent.xcodeproj"
```

**Xcode will open.** If you see a privacy prompt, click "Trust and Open."

---

### Step 2: Configure WebDriverAgentRunner Target

**In Xcode:**

1. **Left Sidebar:** Click on **"WebDriverAgent"** (blue icon at top)
2. **Below that, under TARGETS:** Click **"WebDriverAgentRunner"**
3. **Top tabs:** Click **"Signing & Capabilities"**
4. **Signing section:**
   - ✅ Check: **"Automatically manage signing"**
   - **Team dropdown:**
     - If you see your Apple ID → Select it
     - If empty → Click "Add an Account..." → Sign in with Apple ID
5. **Bundle Identifier:**
   - You'll see: `com.facebook.WebDriverAgentRunner`
   - **Change it to:** `com.rb.WebDriverAgentRunner`
   - (The bundle ID must be unique - can use any name)

---

### Step 3: Configure WebDriverAgentLib Target

**Still in Xcode:**

1. **Left Sidebar, under TARGETS:** Click **"WebDriverAgentLib"**
2. **Top tabs:** Click **"Signing & Capabilities"**
3. **Do the same:**
   - ✅ Check: **"Automatically manage signing"**
   - **Team:** Select your Apple ID
   - **Bundle Identifier:** Change to `com.rb.WebDriverAgentLib`

---

### Step 4: Select Your iPhone as Build Target

**At the very top of Xcode window:**

1. Look for device selector (next to "WebDriverAgentRunner" scheme)
2. Click it and select: **"RB"** (your iPhone)
3. Make sure it says "RB" not "Any iOS Device"

---

### Step 5: Build the Project

**Press ⌘+B** (or menu: Product → Build)

**You should see:**
- Build progress at top
- After 30-60 seconds: **"Build Succeeded"** ✅

**If build fails:**
- Check that both targets have signing configured
- Check that bundle IDs are unique
- Make sure your iPhone is connected and unlocked

---

### Step 6: Trust Developer on iPhone

**On your iPhone:**

1. Go to: **Settings**
2. Scroll to: **General**
3. Scroll to: **VPN & Device Management** (or "Device Management")
4. Under "Developer App" you'll see your Apple ID
5. Tap it → Tap **"Trust"** → Confirm

---

### Step 7: Verify Setup

**Check these:**
- ✅ Build succeeded in Xcode
- ✅ iPhone shows "Developer Mode Enabled" (Settings → Privacy & Security)
- ✅ iPhone trusts your developer certificate
- ✅ iPhone is unlocked
- ✅ Fold app is open on iPhone

---

### Step 8: Run Test Again

```bash
cd appium_tests
source ../venv/bin/activate
pytest tests/test_home_page.py::TestHomePage::test_app_launches_successfully -v
```

---

## 🔍 Troubleshooting

### "No signing certificates found"
**Fix:** Xcode → Settings (⌘,) → Accounts → Add your Apple ID

### "Provisioning profile failed"
**Fix:** Make sure Bundle Identifier is unique (not com.facebook.*)

### "Developer Mode Required" (iOS 16+)
**Fix:** On iPhone: Settings → Privacy & Security → Developer Mode → Enable → Restart

### Build still failing?
**Try:**
1. Clean build: Xcode → Product → Clean Build Folder (⌘⇧K)
2. Build again: ⌘+B
3. Make sure both WebDriverAgentRunner AND WebDriverAgentLib are configured

### "This iPhone is not trusted"
**Fix:**
1. Reconnect iPhone
2. Unlock iPhone
3. You'll see "Trust This Computer?" → Trust

---

## 💡 Remember

- ✅ **Free Apple ID works** - no paid developer account needed
- ✅ **One-time setup** - only do this once
- ✅ **Takes 3-5 minutes** - then tests work forever

---

## 🎯 What Happens After Setup

Once WebDriverAgent is signed and built:
1. Appium can control your iPhone
2. Tests run automatically
3. You never need to do this again (unless you change devices)

---

**Complete these steps, then run the test command!** 🚀
