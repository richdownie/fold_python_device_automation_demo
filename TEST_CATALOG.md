# Test Catalog - Available Tests for Fold App

## 📱 Map Page Tests (test_map_page.py)

Based on your screenshot showing the map with cashback markers, these tests verify the map functionality:

### Smoke Tests
| Test Name | Description | Command |
|-----------|-------------|---------|
| `test_map_view_loads` | Verifies map view loads successfully | `pytest tests/test_map_page.py::TestMapPage::test_map_view_loads -v` |
| `test_map_zoom_gestures` | Tests zoom in/out gestures | `pytest tests/test_map_page.py::TestMapPage::test_map_zoom_gestures -v` |
| `test_map_responsiveness` | Tests multiple gestures in sequence | `pytest tests/test_map_page.py::TestMapPage::test_map_responsiveness -v` |

### Marker Tests
| Test Name | Description |
|-----------|-------------|
| `test_cashback_markers_visible` | Verifies cashback markers ($69, $105, etc.) are visible |
| `test_get_visible_cashback_amounts` | Retrieves and displays all visible cashback amounts |
| `test_print_cashback_details` | Debug test to print marker details |

### Gesture Tests
| Test Name | Description |
|-----------|-------------|
| `test_map_pan_up` | Tests panning map upward |
| `test_map_pan_down` | Tests panning map downward |
| `test_map_pan_left` | Tests panning map left |
| `test_map_pan_right` | Tests panning map right |
| `test_tap_map_center` | Tests tapping center of map |

### Debug Tests
| Test Name | Description |
|-----------|-------------|
| `test_print_all_map_elements` | Prints all UI elements on map page |
| `test_print_page_source_map` | Prints entire page source for inspection |
| `test_get_visible_locations` | Lists all visible location names |

## 🏠 Home Page Tests (test_home_page.py)

General app functionality tests:

### Basic Tests
| Test Name | Description |
|-----------|-------------|
| `test_app_launches_successfully` | Verifies app launches and gets bundle ID |
| `test_home_page_loads` | Checks home page loads with expected elements |
| `test_search_button_visible` | Verifies search button is visible |
| `test_search_button_clickable` | Tests search button can be tapped |

### Navigation Tests
| Test Name | Description |
|-----------|-------------|
| `test_bottom_navigation_visible` | Checks bottom nav bar is visible |
| `test_navigation_icons_clickable` | Tests all 4 navigation icons |

### Gesture Tests
| Test Name | Description |
|-----------|-------------|
| `test_swipe_down_gesture` | Tests swipe down on home page |
| `test_swipe_up_gesture` | Tests swipe up on home page |
| `test_app_background_and_restore` | Tests backgrounding and restoring app |

### Debug Tests
| Test Name | Description |
|-----------|-------------|
| `test_print_page_source` | Prints page source for debugging |
| `test_list_all_elements` | Lists all elements on screen |

## 🚀 Running Tests

### Run All Tests
```bash
cd appium_tests
pytest tests/ -v
```

### Run Specific Test Suite
```bash
# Map tests only
pytest tests/test_map_page.py -v

# Home page tests only
pytest tests/test_home_page.py -v
```

### Run Individual Test
```bash
pytest tests/test_map_page.py::TestMapPage::test_map_view_loads -v
```

### Run by Marker
```bash
# Smoke tests only (quick validation)
pytest tests/ -v -m smoke

# Debug tests only (for finding locators)
pytest tests/ -v -m debug -s
```

### Run with Options
```bash
# Verbose output
pytest tests/ -vv

# Show print statements
pytest tests/ -v -s

# Stop on first failure
pytest tests/ -v -x

# Generate HTML report
pytest tests/ -v --html=report.html --self-contained-html

# Run in parallel (faster)
pytest tests/ -v -n 2
```

## 🎯 Recommended Test Execution Order

### 1. First Time Setup
```bash
# Verify app launches
pytest tests/test_home_page.py::TestHomePage::test_app_launches_successfully -v
```

### 2. Verify Map Functionality
```bash
# Check map loads
pytest tests/test_map_page.py::TestMapPage::test_map_view_loads -v

# Check markers visible
pytest tests/test_map_page.py::TestMapPage::test_cashback_markers_visible -v
```

### 3. Debug and Find Locators
```bash
# Print page source
pytest tests/test_map_page.py::TestMapPage::test_print_page_source_map -v -s

# List all elements
pytest tests/test_map_page.py::TestMapPage::test_print_all_map_elements -v -s
```

### 4. Run Full Suite
```bash
# All tests
pytest tests/ -v

# Or just smoke tests
pytest tests/ -v -m smoke
```

## 📊 Test Markers

Tests are tagged with markers for easy filtering:

| Marker | Description | Usage |
|--------|-------------|-------|
| `smoke` | Quick validation tests | `pytest -m smoke` |
| `debug` | Tests that print debug info | `pytest -m debug -s` |
| `slow` | Tests that take longer | `pytest -m "not slow"` to skip |

## 🔍 Finding the Right Tests to Run

### "I want to verify the map works"
```bash
pytest tests/test_map_page.py::TestMapPage::test_map_view_loads -v
pytest tests/test_map_page.py::TestMapPage::test_cashback_markers_visible -v
```

### "I want to test gestures"
```bash
pytest tests/test_map_page.py -v -k "gesture or pan"
```

### "I want to find element locators"
```bash
pytest tests/ -v -m debug -s
```

### "I want quick validation"
```bash
pytest tests/ -v -m smoke
```

### "I want to see what cashback amounts are visible"
```bash
pytest tests/test_map_page.py::TestMapPage::test_get_visible_cashback_amounts -v -s
```

## 📈 Understanding Test Results

### ✅ PASSED
- Test executed successfully
- All assertions passed
- Element interactions worked

### ❌ FAILED
- Test encountered an error
- Assertion failed
- Element not found (likely needs locator update)
- Screenshot saved in `appium_tests/screenshots/`

### ⚠️ SKIPPED
- Test was skipped (usually marked with `@pytest.mark.skip`)

## 🛠️ Customizing Tests

All tests are in `appium_tests/tests/` and use page objects from `appium_tests/pages/`.

To add new tests:
1. Open `test_map_page.py` or `test_home_page.py`
2. Add a new test method (must start with `test_`)
3. Use page object methods for interactions
4. Run with pytest

Example:
```python
def test_my_new_feature(self):
    """Test description"""
    assert self.map_page.is_map_page_loaded()
    # Add your test steps
```

## 📝 Test Reports

### Console Output
Basic test results shown in terminal

### HTML Report
```bash
pytest tests/ -v --html=report.html --self-contained-html
open report.html  # View in browser
```

### Screenshots
Automatically taken on failure:
- Location: `appium_tests/screenshots/`
- Named: `test_name_timestamp.png`

## 🎓 Next Steps

1. Run `test_app_launches_successfully` to verify basic connectivity
2. Run debug tests to find actual element locators
3. Update page objects with correct locators
4. Run smoke tests for quick validation
5. Add custom tests for your specific use cases

---

**Total Tests Available:** 30+
**Estimated First Run Time:** 3-5 minutes
**Recommended Starting Point:** `make test-smoke`
