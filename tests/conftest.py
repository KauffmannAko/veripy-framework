"""
Conftest.py - Central configuration and fixtures for the test automation framework.

This file contains:
- Pytest configuration and hooks
- Reusable fixtures for common test scenarios
- Setup for logging, environment variables, and test data
- Placeholder fixtures for future Playwright integration

Best Practices:
- Keep fixtures focused and single-purpose
- Use dependency injection for complex setups
- Document all fixtures with clear docstrings
- Use appropriate scopes (function, class, module, session)
"""

import os
import logging
import pytest
from typing import Dict, Any
from pathlib import Path


# =============================================================================
# LOGGING SETUP
# =============================================================================

def setup_logging():
    """Configure logging for the test framework."""
    log_level = os.getenv('LOG_LEVEL', 'INFO').upper()
    log_format = '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    
    logging.basicConfig(
        level=getattr(logging, log_level),
        format=log_format,
        handlers=[
            logging.StreamHandler(),
            logging.FileHandler('test_execution.log')
        ]
    )
    
    return logging.getLogger(__name__)

# Initialize logger
logger = setup_logging()


# =============================================================================
# ENVIRONMENT AND CONFIGURATION FIXTURES
# =============================================================================

@pytest.fixture(scope="session")
def test_environment():
    """
    Session-scoped fixture providing environment configuration.
    
    Returns:
        Dict containing environment-specific configuration values
    """
    env = os.getenv('TEST_ENV', 'staging').lower()
    
    configs = {
        'staging': {
            'base_url': 'https://staging.example.com',
            'api_url': 'https://api-staging.example.com',
            'timeout': 30,
            'retry_attempts': 3
        },
        'production': {
            'base_url': 'https://example.com',
            'api_url': 'https://api.example.com',
            'timeout': 60,
            'retry_attempts': 1
        },
        'local': {
            'base_url': 'http://localhost:3000',
            'api_url': 'http://localhost:8000',
            'timeout': 10,
            'retry_attempts': 5
        }
    }
    
    config = configs.get(env, configs['staging'])
    logger.info(f"Using {env} environment configuration")
    
    return {
        'environment': env,
        'config': config
    }


@pytest.fixture(scope="session")
def test_data():
    """
    Session-scoped fixture providing test data.
    
    Returns:
        Dict containing common test data
    """
    return {
        'valid_user': {
            'username': 'testuser@example.com',
            'password': 'TestPassword123!'
        },
        'invalid_user': {
            'username': 'invalid@example.com',
            'password': 'WrongPassword'
        },
        'test_product': {
            'name': 'Test Product',
            'price': 99.99,
            'category': 'Electronics'
        }
    }


# =============================================================================
# UTILITY FIXTURES
# =============================================================================

@pytest.fixture(scope="function")
def temp_file():
    """
    Function-scoped fixture providing a temporary file path.
    
    Yields:
        Path object for a temporary file
    """
    import tempfile
    with tempfile.NamedTemporaryFile(delete=False, suffix='.txt') as tmp_file:
        yield Path(tmp_file.name)
    
    # Cleanup after test
    try:
        os.unlink(tmp_file.name)
    except OSError:
        pass


@pytest.fixture(scope="function")
def random_string():
    """
    Function-scoped fixture providing a random string for unique test data.
    
    Returns:
        Random string for test data uniqueness
    """
    import uuid
    return str(uuid.uuid4())[:8]


# =============================================================================
# API TESTING FIXTURES (Placeholder for future expansion)
# =============================================================================

@pytest.fixture(scope="session")
def api_client():
    """
    Session-scoped fixture for API client (placeholder for future implementation).
    
    TODO: Implement actual API client when needed
    - Consider using requests, httpx, or similar
    - Add authentication handling
    - Add request/response logging
    
    Returns:
        Placeholder API client object
    """
    class PlaceholderAPIClient:
        def __init__(self, base_url: str):
            self.base_url = base_url
            logger.info(f"API Client initialized for {base_url}")
        
        def get(self, endpoint: str):
            logger.info(f"GET request to {self.base_url}{endpoint}")
            return {"status": "placeholder", "endpoint": endpoint}
    
    return PlaceholderAPIClient("https://api.example.com")


# =============================================================================
# PLAYWRIGHT INTEGRATION PLACEHOLDERS
# =============================================================================

@pytest.fixture(scope="session")
def browser_context():
    """
    Session-scoped fixture for browser context (placeholder for Playwright).
    
    TODO: Implement when Playwright is added:
    - Browser launch configuration
    - Context settings (viewport, user agent, etc.)
    - Screenshot and video recording setup
    - Performance monitoring
    
    Returns:
        Placeholder browser context object
    """
    class PlaceholderBrowserContext:
        def __init__(self):
            self.name = "playwright-placeholder"
            logger.info("Playwright browser context placeholder initialized")
        
        def new_page(self):
            logger.info("Creating new page placeholder")
            return PlaceholderPage()
    
    return PlaceholderBrowserContext()


@pytest.fixture(scope="function")
def page(browser_context):
    """
    Function-scoped fixture for browser page (placeholder for Playwright).
    
    TODO: Implement when Playwright is added:
    - Page navigation helpers
    - Element interaction utilities
    - Assertion helpers for UI elements
    - Screenshot capture on failure
    
    Args:
        browser_context: Browser context fixture
        
    Returns:
        Placeholder page object
    """
    class PlaceholderPage:
        def __init__(self):
            self.url = None
            logger.info("Playwright page placeholder created")
        
        def goto(self, url: str):
            self.url = url
            logger.info(f"Navigating to {url} (placeholder)")
        
        def screenshot(self, path: str = None):
            logger.info(f"Taking screenshot to {path} (placeholder)")
    
    return browser_context.new_page()


# =============================================================================
# TEST EXECUTION HOOKS
# =============================================================================

def pytest_configure(config):
    """Pytest configuration hook - runs once at the start of test collection."""
    logger.info("Test automation framework initialized")
    logger.info(f"Python version: {config.getoption('python_version')}")
    logger.info(f"Test environment: {os.getenv('TEST_ENV', 'staging')}")


def pytest_collection_modifyitems(config, items):
    """Hook to modify test items after collection."""
    for item in items:
        # Add markers based on test file location
        if "api" in str(item.fspath):
            item.add_marker(pytest.mark.api)
        elif "ui" in str(item.fspath):
            item.add_marker(pytest.mark.ui)
        elif "unit" in str(item.fspath):
            item.add_marker(pytest.mark.unit)


def pytest_runtest_setup(item):
    """Hook that runs before each test."""
    logger.info(f"Starting test: {item.name}")


def pytest_runtest_teardown(item, nextitem):
    """Hook that runs after each test."""
    logger.info(f"Completed test: {item.name}")


# =============================================================================
# CUSTOM MARKERS
# =============================================================================

def pytest_configure(config):
    """Register custom markers."""
    config.addinivalue_line(
        "markers", "api: mark test as API test"
    )
    config.addinivalue_line(
        "markers", "ui: mark test as UI test (Playwright)"
    )
    config.addinivalue_line(
        "markers", "unit: mark test as unit test"
    )
    config.addinivalue_line(
        "markers", "slow: mark test as slow running"
    )
    config.addinivalue_line(
        "markers", "integration: mark test as integration test"
    )
