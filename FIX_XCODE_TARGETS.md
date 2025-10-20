# 🎯 Fix: Select the Correct Targets in Xcode

## ⚠️ You're Looking at the Wrong Target

Your screenshot shows "IntegrationApp" - that's **NOT** the target we need to configure.

## ✅ Here's What to Do:

### Step 1: Find the Correct Targets

**In Xcode's left sidebar:**

1. Look for the **blue icon** at the very top (says "WebDriverAgent")
2. Click it
3. **Below** that, you'll see a list under **"TARGETS"**
4. You'll see several targets including:
   - IntegrationApp (❌ ignore this one)
   - WebDriverAgentLib (✅ need this)
   - **WebDriverAgentRunner** (✅ need this - start here!)
   - WebDriverAgentRunner_tvOS (❌ ignore)

### Step 2: Configure WebDriverAgentRunner (Not IntegrationApp!)

**Click on "WebDriverAgentRunner"** (without _tvOS)

Then:
1. **Top tabs:** Click **"Signing & Capabilities"**
2. ✅ Check **"Automatically manage signing"**
3. **Team dropdown:** Select your Apple ID
   - If it says "Add Account..." → Click it and sign in with Apple ID
4. **Bundle Identifier:**
   - Should show: `com.facebook.WebDriverAgentRunner`
   - Change to: `com.rb.WebDriverAgentRunner`

### Step 3: Configure WebDriverAgentLib

**Click on "WebDriverAgentLib"** (in the same targets list)

Then:
1. **Top tabs:** Click **"Signing & Capabilities"**
2. ✅ Check **"Automatically manage signing"**
3. **Team dropdown:** Select your Apple ID
4. **Bundle Identifier:** Change to `com.rb.WebDriverAgentLib`

### Step 4: Build

1. **Top of Xcode:** Select device **"RB"** (your iPhone)
2. Press **⌘+B** to build
3. Wait for **"Build Succeeded"**

---

## 🔍 Visual Guide - Where to Click

```
Left Sidebar:
├── 📘 WebDriverAgent (blue icon) ← Click this first
└── TARGETS
    ├── IntegrationApp ❌ (ignore - you were here)
    ├── WebDriverAgentLib ✅ (configure this second)
    ├── WebDriverAgentRunner ✅ (configure this first)
    └── WebDriverAgentRunner_tvOS ❌ (ignore)
```

---

## 💡 Key Point

**IntegrationApp is NOT what we need.**

We need:
- ✅ **WebDriverAgentRunner**
- ✅ **WebDriverAgentLib**

---

## 🎯 After Configuring Both Targets

Run the test:
```bash
cd appium_tests
source ../venv/bin/activate
pytest tests/test_home_page.py::TestHomePage::test_app_launches_successfully -v
```

---

**Click on WebDriverAgentRunner target (not IntegrationApp) and configure signing!** 🚀
