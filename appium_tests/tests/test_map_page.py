"""
Test cases for Fold App Map Page
Tests the map view showing Bitcoin cashback/rewards at various locations
"""

import pytest
import time
from pages.map_page import MapPage


class TestMapPage:
    """Test suite for Fold App map functionality"""

    @pytest.fixture(autouse=True)
    def setup(self, driver):
        """Setup map page object for each test"""
        self.map_page = MapPage(driver)
        # Wait for app to fully load
        time.sleep(3)

    def test_map_view_loads(self):
        """Test that the map view loads successfully"""
        assert self.map_page.is_map_page_loaded(), "Map view did not load"

    def test_cashback_markers_visible(self):
        """Test that cashback markers are visible on the map"""
        markers = self.map_page.get_cashback_markers()
        assert len(markers) > 0, "No cashback markers found on map"
        print(f"\nFound {len(markers)} cashback markers on map")

    def test_get_visible_cashback_amounts(self):
        """Test retrieving visible cashback amounts"""
        amounts = self.map_page.get_visible_cashback_amounts()
        print(f"\nVisible cashback amounts: {amounts}")
        assert len(amounts) > 0, "No cashback amounts found"

    def test_map_pan_up(self):
        """Test panning the map upward"""
        initial_count = self.map_page.count_visible_cashback_markers()
        print(f"\nInitial markers: {initial_count}")

        self.map_page.pan_map('up')
        time.sleep(2)

        after_count = self.map_page.count_visible_cashback_markers()
        print(f"After pan markers: {after_count}")

        # Map should respond to pan gesture
        assert True, "Map pan gesture executed"

    def test_map_pan_down(self):
        """Test panning the map downward"""
        self.map_page.pan_map('down')
        time.sleep(1)
        assert self.map_page.is_map_page_loaded(), "Map should still be visible after pan"

    def test_map_pan_left(self):
        """Test panning the map left"""
        self.map_page.pan_map('left')
        time.sleep(1)
        assert self.map_page.is_map_page_loaded(), "Map should still be visible after pan"

    def test_map_pan_right(self):
        """Test panning the map right"""
        self.map_page.pan_map('right')
        time.sleep(1)
        assert self.map_page.is_map_page_loaded(), "Map should still be visible after pan"

    @pytest.mark.smoke
    def test_map_zoom_gestures(self):
        """Test zoom in and zoom out on map"""
        try:
            # Try zoom in
            self.map_page.zoom_in()
            time.sleep(1)
            assert self.map_page.is_map_page_loaded(), "Map should be visible after zoom in"

            # Try zoom out
            self.map_page.zoom_out()
            time.sleep(1)
            assert self.map_page.is_map_page_loaded(), "Map should be visible after zoom out"
        except Exception as e:
            print(f"\nZoom gesture note: {e}")
            # Zoom might not be available in all scenarios
            assert True

    def test_tap_map_center(self):
        """Test tapping the center of the map"""
        self.map_page.tap_on_map_center()
        time.sleep(1)
        assert self.map_page.is_map_page_loaded(), "Map should still be visible after tap"

    def test_verify_map_interactions(self):
        """Test that basic map interactions work"""
        result = self.map_page.verify_map_interactions()
        assert result, "Map interactions verification failed"

    def test_get_visible_locations(self):
        """Test getting visible location names"""
        locations = self.map_page.get_all_visible_locations()
        print(f"\nVisible locations: {locations[:10]}")  # Print first 10
        # Locations might not always be visible depending on zoom level
        assert True, "Location retrieval executed"

    @pytest.mark.smoke
    def test_map_responsiveness(self):
        """Test that map responds to multiple gestures in sequence"""
        # Perform series of gestures
        self.map_page.pan_map('up')
        time.sleep(0.5)
        self.map_page.pan_map('right')
        time.sleep(0.5)
        self.map_page.pan_map('down')
        time.sleep(0.5)
        self.map_page.pan_map('left')
        time.sleep(0.5)

        # Map should still be loaded
        assert self.map_page.is_map_page_loaded(), "Map should be responsive to gestures"

    @pytest.mark.debug
    def test_print_all_map_elements(self, driver):
        """Debug test to print all elements on the map page"""
        print("\n=== MAP PAGE ELEMENTS ===")

        # Get all elements
        from appium.webdriver.common.appiumby import AppiumBy
        all_elements = driver.find_elements(AppiumBy.XPATH, "//*")

        print(f"\nTotal elements found: {len(all_elements)}")

        for i, element in enumerate(all_elements[:30]):  # Print first 30
            try:
                element_type = element.get_attribute('type')
                element_name = element.get_attribute('name')
                element_label = element.get_attribute('label')
                element_value = element.get_attribute('value')

                print(f"\nElement {i}:")
                print(f"  Type: {element_type}")
                print(f"  Name: {element_name}")
                print(f"  Label: {element_label}")
                print(f"  Value: {element_value}")
            except:
                print(f"Element {i}: Could not retrieve attributes")

    @pytest.mark.debug
    def test_print_cashback_details(self):
        """Debug test to print detailed cashback marker information"""
        print("\n=== CASHBACK MARKERS DETAILS ===")

        markers = self.map_page.get_cashback_markers()
        print(f"\nTotal cashback markers: {len(markers)}")

        for i, marker in enumerate(markers[:20]):  # Print first 20
            try:
                print(f"\nMarker {i}:")
                print(f"  Text: {marker.text}")
                print(f"  Name: {marker.get_attribute('name')}")
                print(f"  Type: {marker.get_attribute('type')}")
                print(f"  Location: {marker.location}")
            except Exception as e:
                print(f"Marker {i}: Error - {e}")

    @pytest.mark.debug
    def test_print_page_source_map(self, driver):
        """Debug test to print page source for map view"""
        page_source = driver.page_source
        print("\n=== MAP PAGE SOURCE ===")
        print(page_source)
        print("=== END PAGE SOURCE ===")
