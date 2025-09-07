# VeriPy Framework - Python Test Automation Framework

[![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)](https://www.python.org/downloads/)
[![Pytest](https://img.shields.io/badge/Pytest-7.4+-green.svg)](https://docs.pytest.org/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

A comprehensive, industry-standard Python test automation framework designed for scalability, maintainability, and extensibility. Built with pytest and prepared for Playwright integration.

## 🚀 Features

- **Modular Architecture**: Clean separation of concerns with configurable components
- **Environment Management**: Support for multiple environments (local, staging, production)
- **Comprehensive Logging**: Structured logging with rotation and multiple handlers
- **Fixture Management**: Reusable fixtures with proper scoping and dependency injection
- **CI/CD Ready**: GitHub Actions workflow with comprehensive testing matrix
- **Playwright Ready**: Placeholder structure and fixtures for future UI automation
- **Reporting**: HTML and JUnit XML reports for CI/CD integration
- **Type Safety**: Pydantic-based configuration with validation

## 📁 Project Structure

```
veripy-framework/
├── .github/workflows/          # CI/CD configuration
├── config/                     # Configuration management
│   ├── __init__.py
│   └── settings.py            # Environment and app configuration
├── tests/                      # Test files
│   ├── __init__.py
│   ├── conftest.py            # Pytest configuration and fixtures
│   └── test_sample.py         # Sample tests and examples
├── utils/                      # Utility modules
│   ├── __init__.py
│   └── logger.py              # Logging utilities
├── .env.example               # Environment variables template
├── .gitignore                 # Git ignore rules
├── LICENSE                    # MIT License
├── pytest.ini                # Pytest configuration
├── README.md                  # This file
└── requirements.txt           # Python dependencies
```

## 🚀 Features

- **Modular Architecture**: Clean separation of concerns with configurable components
- **Environment Management**: Support for multiple environments (local, staging, production)
- **Comprehensive Logging**: Structured logging with rotation and multiple handlers
- **Fixture Management**: Reusable fixtures with proper scoping and dependency injection
- **CI/CD Ready**: GitHub Actions workflow with comprehensive testing matrix
- **Playwright Ready**: Placeholder structure and fixtures for future UI automation
- **Reporting**: HTML and JUnit XML reports for CI/CD integration
- **Type Safety**: Pydantic-based configuration with validation

## 📁 Project Structure

```
veripy-framework/
├── .github/workflows/          # CI/CD configuration
├── config/                     # Configuration management
│   ├── __init__.py
│   └── settings.py            # Environment and app configuration
├── tests/                      # Test files
│   ├── __init__.py
│   ├── conftest.py            # Pytest configuration and fixtures
│   └── test_sample.py         # Sample tests and examples
├── utils/                      # Utility modules
│   ├── __init__.py
│   └── logger.py              # Logging utilities
├── .env.example               # Environment variables template
├── .gitignore                 # Git ignore rules
├── LICENSE                    # MIT License
├── pytest.ini                # Pytest configuration
├── README.md                  # This file
└── requirements.txt           # Python dependencies
```

## 🛠️ Installation

### Prerequisites

- Python 3.9 or higher
- pip (Python package installer)
- Git

### Setup

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd veripy-framework
   ```

2. **Create and activate virtual environment**
   ```bash
   python -m venv .venv
   
   # On Windows
   .venv\Scripts\activate
   
   # On macOS/Linux
   source .venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment**
   ```bash
   cp env.example .env
   # Edit .env with your configuration values
   ```

## ⚙️ Configuration

### Environment Variables

The framework supports multiple environments through environment variables:

- `TEST_ENV`: Environment name (local, staging, production)
- `LOG_LEVEL`: Logging level (DEBUG, INFO, WARNING, ERROR, CRITICAL)
- `BASE_URL`: Application base URL
- `API_URL`: API endpoint URL
- `TIMEOUT`: Test timeout in seconds
- `HEADLESS`: Run in headless mode (true/false)

### Environment-Specific Configs

```python
# Local development
TEST_ENV=local
BASE_URL=http://localhost:3000
TIMEOUT=10

# Staging
TEST_ENV=staging
BASE_URL=https://staging.example.com
TIMEOUT=30

# Production
TEST_ENV=production
BASE_URL=https://example.com
TIMEOUT=60
```

## 🧪 Running Tests

### Basic Test Execution

```bash
# Run all tests
pytest

# Run with verbose output
pytest -v

# Run specific test file
pytest tests/test_sample.py

# Run tests by marker
pytest -m "unit"
pytest -m "api"
pytest -m "ui"
```

### Test Categories

The framework includes several test categories:

- **Unit Tests** (`@pytest.mark.unit`): Fast, isolated tests
- **Integration Tests** (`@pytest.mark.integration`): Tests with external dependencies
- **API Tests** (`@pytest.mark.api`): API endpoint testing
- **UI Tests** (`@pytest.mark.ui`): Browser automation (Playwright placeholder)
- **E2E Tests** (`@pytest.mark.e2e`): End-to-end testing

### Test Markers

```bash
# Run only fast tests
pytest -m "not slow"

# Run smoke tests
pytest -m "smoke"

# Run regression tests
pytest -m "regression"

# Run tests for specific environment
pytest -m "staging"
```

## 🔧 Fixtures

### Available Fixtures

The framework provides several built-in fixtures:

- **`test_environment`**: Environment configuration (session-scoped)
- **`test_data`**: Common test data (session-scoped)
- **`temp_file`**: Temporary file for testing (function-scoped)
- **`random_string`**: Random string generator (function-scoped)
- **`api_client`**: API client placeholder (session-scoped)
- **`browser_context`**: Browser context placeholder (session-scoped)
- **`page`**: Browser page placeholder (function-scoped)

### Using Fixtures

```python
def test_example(test_environment, test_data):
    """Example test using fixtures."""
    env = test_environment['environment']
    user = test_data['valid_user']
    
    assert env in ['local', 'staging', 'production']
    assert 'username' in user
```

### Creating Custom Fixtures

```python
@pytest.fixture(scope="function")
def custom_fixture():
    """Custom fixture example."""
    # Setup
    data = {"key": "value"}
    yield data
    # Teardown (optional)
    data.clear()
```

## 📊 Reporting

### HTML Reports

```bash
# Generate HTML report
pytest --html=reports/report.html --self-contained-html

# Generate report with coverage
pytest --cov=. --cov-report=html
```

### JUnit XML

```bash
# Generate JUnit XML for CI/CD
pytest --junitxml=reports/junit.xml
```

### Allure Reports

```bash
# Generate Allure report
pytest --alluredir=reports/allure-results

# View Allure report
allure serve reports/allure-results
```

## 🚀 CI/CD Integration

### GitHub Actions

The framework includes a comprehensive GitHub Actions workflow:

- **Matrix Testing**: Multiple Python versions and test types
- **Code Quality**: Linting, formatting, and type checking
- **Security**: Vulnerability scanning and security linting
- **UI Testing**: Playwright integration (when ready)
- **Performance**: Load testing capabilities
- **Notifications**: Failure alerts and status updates

### Local CI Simulation

```bash
# Run linting
black --check .
isort --check-only .
flake8 .
mypy config/ utils/ tests/

# Run security checks
bandit -r .
safety check
```

## 🔮 Playwright Integration

### Current Status

The framework includes comprehensive placeholders for Playwright integration:

- **Fixtures**: `browser_context` and `page` fixtures ready
- **Configuration**: Environment variables for browser settings
- **Test Structure**: UI test examples and patterns
- **CI/CD**: GitHub Actions workflow prepared

### Future Implementation

When ready to add Playwright:

1. **Install Playwright**
   ```bash
   pip install playwright
   playwright install
   ```

2. **Update requirements.txt**
   ```bash
   # Uncomment Playwright dependencies
   playwright>=1.40.0
   pytest-playwright>=0.4.0
   ```

3. **Implement Real Fixtures**
   ```python
   # Replace placeholder fixtures in conftest.py
   # Add real browser automation logic
   ```

4. **Run UI Tests**
   ```bash
   pytest -m "ui"
   ```

## 📝 Writing Tests

### Test Structure

```python
class TestFeature:
    """Test class for specific feature."""
    
    def test_specific_functionality(self, fixture1, fixture2):
        """Test specific functionality."""
        # Arrange
        expected = "expected_value"
        
        # Act
        actual = function_under_test()
        
        # Assert
        assert actual == expected
```

### Best Practices

1. **Descriptive Names**: Use clear, descriptive test and function names
2. **Single Responsibility**: Each test should test one specific thing
3. **Proper Assertions**: Use specific assertions with clear error messages
4. **Fixture Usage**: Leverage fixtures for setup and teardown
5. **Documentation**: Document complex tests and business logic
6. **Data Management**: Use test data fixtures for consistent test data

### Test Data Management

```python
# Use parameterized tests for multiple scenarios
@pytest.mark.parametrize("input,expected", [
    (1, 1),
    (2, 4),
    (3, 9),
])
def test_square(input, expected):
    assert input ** 2 == expected
```

## 🐛 Debugging

### Logging

The framework provides comprehensive logging:

```python
from utils.logger import get_logger

logger = get_logger("test_name")

def test_example():
    logger.info("Starting test")
    logger.log_step("Setup", "Initializing test data")
    # ... test logic
    logger.log_test_end("test_example", "PASS")
```

### Debug Mode

```bash
# Run with debug logging
LOG_LEVEL=DEBUG pytest -v

# Run single test with debug output
pytest tests/test_sample.py::TestSampleFunctionality::test_basic_functionality -v -s
```

### Pytest Options

```bash
# Stop on first failure
pytest --maxfail=1

# Show local variables in tracebacks
pytest --tb=long

# Run tests in parallel
pytest -n auto

# Rerun failed tests
pytest --reruns 2
```

## 🔒 Security

### Environment Variables

- Never commit `.env` files to version control
- Use `.env.example` as a template
- Store sensitive data in CI/CD secrets

### Dependency Management

- Regular security updates with `safety check`
- Code quality tools (bandit, flake8)
- Automated vulnerability scanning in CI/CD

## 🤝 Contributing

### Development Setup

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests for new functionality
5. Ensure all tests pass
6. Submit a pull request

### Code Standards

- Follow PEP 8 style guidelines
- Use type hints where appropriate
- Write comprehensive docstrings
- Maintain test coverage above 80%

## 📚 Additional Resources

### Documentation

- [Pytest Documentation](https://docs.pytest.org/)
- [Pydantic Documentation](https://pydantic-docs.helpmanual.io/)
- [Python Testing Best Practices](https://realpython.com/python-testing/)

### Tools

- **Code Quality**: Black, isort, flake8, mypy
- **Security**: Bandit, Safety
- **Performance**: Locust
- **UI Testing**: Playwright (when added)

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🆘 Support

### Common Issues

1. **Import Errors**: Ensure virtual environment is activated
2. **Fixture Errors**: Check fixture scope and dependencies
3. **Configuration Issues**: Verify `.env` file and environment variables
4. **Test Failures**: Check logs and use debug mode for more information

### Getting Help

- Check the test examples in `tests/test_sample.py`
- Review fixture documentation in `tests/conftest.py`
- Examine configuration in `config/settings.py`
- Check CI/CD logs for automated testing issues

---

**Happy Testing! 🧪✨**
