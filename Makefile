.PHONY: help install setup check test test-verbose test-smoke test-debug clean device-info

help:
	@echo "Appium iOS Test Suite - Available Commands"
	@echo "==========================================="
	@echo ""
	@echo "Setup Commands:"
	@echo "  make install      - Install all dependencies"
	@echo "  make setup        - Create virtual environment and install dependencies"
	@echo "  make check        - Check setup and verify configuration"
	@echo "  make device-info  - Get connected device information"
	@echo ""
	@echo "Test Commands:"
	@echo "  make test         - Run all tests"
	@echo "  make test-verbose - Run tests with verbose output"
	@echo "  make test-smoke   - Run smoke tests only"
	@echo "  make test-debug   - Run debug tests to find element locators"
	@echo "  make test-report  - Run tests and generate HTML report"
	@echo ""
	@echo "Utility Commands:"
	@echo "  make clean        - Clean up generated files"
	@echo "  make lint         - Run code quality checks"
	@echo ""

install:
	@echo "Installing dependencies..."
	pip install -r requirements.txt

setup:
	@echo "Running complete setup..."
	./install.sh

setup-manual:
	@echo "Setting up virtual environment..."
	python3 -m venv venv
	@echo "Activating virtual environment..."
	@echo "Run: source venv/bin/activate"
	@echo "Then run: make install"

check:
	@echo "Running setup checks..."
	python3 check_setup.py

device-info:
	@echo "Getting device information..."
	python3 get_device_info.py

find-bundle:
	@echo "Finding Fold app bundle ID..."
	./find_bundle_id.sh

test:
	@echo "Running all tests..."
	cd appium_tests && pytest tests/ -v

test-verbose:
	@echo "Running tests with verbose output..."
	cd appium_tests && pytest tests/ -vv -s

test-smoke:
	@echo "Running smoke tests..."
	cd appium_tests && pytest tests/ -v -m smoke

test-debug:
	@echo "Running debug tests..."
	cd appium_tests && pytest tests/ -v -m debug -s

test-report:
	@echo "Running tests and generating HTML report..."
	cd appium_tests && pytest tests/ -v --html=report.html --self-contained-html
	@echo "Report generated: appium_tests/report.html"

test-parallel:
	@echo "Running tests in parallel..."
	cd appium_tests && pytest tests/ -v -n 2

clean:
	@echo "Cleaning up..."
	find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null || true
	find . -type f -name "*.pyc" -delete 2>/dev/null || true
	find . -type d -name ".pytest_cache" -exec rm -rf {} + 2>/dev/null || true
	rm -rf appium_tests/screenshots/* 2>/dev/null || true
	rm -f appium_tests/report.html 2>/dev/null || true
	rm -f appium.log 2>/dev/null || true
	@echo "Clean complete"

lint:
	@echo "Running code quality checks..."
	@which pylint > /dev/null || (echo "Installing pylint..." && pip install pylint)
	pylint appium_tests --disable=C0111,C0103

format:
	@echo "Formatting code..."
	@which black > /dev/null || (echo "Installing black..." && pip install black)
	black appium_tests/

start-appium:
	@echo "Starting Appium server..."
	@echo "Press Ctrl+C to stop"
	appium

stop-appium:
	@echo "Stopping Appium server..."
	pkill -f appium || echo "Appium server not running"
