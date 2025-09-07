# =============================================================================
# VERIPY FRAMEWORK MAKEFILE
# =============================================================================
# This Makefile provides common commands for development and testing
# =============================================================================

.PHONY: help install test test-unit test-api test-ui lint format clean setup run-example

# Default target
help:
	@echo "VeriPy Framework - Available Commands:"
	@echo ""
	@echo "Setup & Installation:"
	@echo "  setup          - Set up the development environment"
	@echo "  install        - Install dependencies"
	@echo "  install-dev    - Install development dependencies"
	@echo ""
	@echo "Testing:"
	@echo "  test           - Run all tests"
	@echo "  test-unit      - Run unit tests only"
	@echo "  test-api       - Run API tests only"
	@echo "  test-ui        - Run UI tests only (when Playwright is added)"
	@echo "  test-coverage  - Run tests with coverage report"
	@echo "  test-parallel  - Run tests in parallel"
	@echo ""
	@echo "Code Quality:"
	@echo "  lint           - Run all linting tools"
	@echo "  format         - Format code with Black and isort"
	@echo "  type-check     - Run type checking with mypy"
	@echo "  security       - Run security checks"
	@echo ""
	@echo "Utilities:"
	@echo "  clean          - Clean generated files and directories"
	@echo "  docs           - Generate documentation"
	@echo "  run-example    - Run example test"
	@echo "  validate       - Validate configuration and setup"

# =============================================================================
# SETUP & INSTALLATION
# =============================================================================

setup: install install-dev
	@echo "Setting up development environment..."
	@mkdir -p logs reports screenshots videos
	@cp env.example .env
	@echo "Development environment setup complete!"
	@echo "Please edit .env file with your configuration values."

install:
	@echo "Installing testing dependencies..."
	pip install -r requirements.txt

install-dev:
	@echo "Installing static analysis dependencies..."
	pip install black flake8 isort mypy bandit safety

# =============================================================================
# TESTING
# =============================================================================

test:
	@echo "Running all tests..."
	pytest tests/ -v --html=reports/report.html --self-contained-html

test-unit:
	@echo "Running unit tests..."
	pytest tests/ -m "unit" -v --html=reports/report-unit.html --self-contained-html

test-api:
	@echo "Running API tests..."
	pytest tests/ -m "api" -v --html=reports/report-api.html --self-contained-html

test-ui:
	@echo "Running UI tests..."
	@echo "Note: UI tests require Playwright to be installed"
	pytest tests/ -m "ui" -v --html=reports/report-ui.html --self-contained-html

test-coverage:
	@echo "Running tests with coverage..."
	pytest tests/ --cov=. --cov-report=html --cov-report=term-missing -v

test-parallel:
	@echo "Running tests in parallel..."
	pytest tests/ -n auto -v

test-fast:
	@echo "Running fast tests only..."
	pytest tests/ -m "not slow" -v

test-smoke:
	@echo "Running smoke tests..."
	pytest tests/ -m "smoke" -v

# =============================================================================
# CODE QUALITY
# =============================================================================

lint:
	@echo "Running linting checks..."
	@echo "Checking code formatting with Black..."
	black --check --diff .
	@echo "Checking import sorting with isort..."
	isort --check-only --diff .
	@echo "Running flake8..."
	flake8 . --count --select=E9,F63,F7,F82 --show-source --statistics

format:
	@echo "Formatting code..."
	black .
	isort .

type-check:
	@echo "Running type checking..."
	mypy config/ utils/ tests/ --ignore-missing-imports

security:
	@echo "Running security checks..."
	bandit -r . -f json -o bandit-report.json || true
	safety check --json --output safety-report.json || true

# =============================================================================
# UTILITIES
# =============================================================================

clean:
	@echo "Cleaning generated files and directories..."
	rm -rf __pycache__/
	rm -rf .pytest_cache/
	rm -rf .coverage
	rm -rf htmlcov/
	rm -rf reports/
	rm -rf logs/
	rm -rf screenshots/
	rm -rf videos/
	rm -rf test_output/
	rm -rf .mypy_cache/
	rm -f *.log
	rm -f bandit-report.json
	rm -f safety-report.json
	@echo "Cleanup complete!"

docs:
	@echo "Generating documentation..."
	@echo "Documentation generation not yet implemented"
	@echo "Use README.md for current documentation"

run-example:
	@echo "Running example test..."
	pytest tests/test_sample.py::TestSampleFunctionality::test_basic_functionality -v -s

validate:
	@echo "Validating configuration and setup..."
	@python -c "from config.settings import settings; print(f'Environment: {settings.test_env}'); print(f'Base URL: {settings.base_url}'); print('Configuration validation passed!')"
	@echo "Checking test discovery..."
	pytest --collect-only -q

# =============================================================================
# DEVELOPMENT WORKFLOW
# =============================================================================

dev-setup: setup
	@echo "Setting up development workflow..."
	@echo "Installing pre-commit hooks..."
	@pip install pre-commit
	@pre-commit install
	@echo "Development workflow setup complete!"

pre-commit: format lint type-check security
	@echo "All pre-commit checks passed!"

# =============================================================================
# CI/CD HELPERS
# =============================================================================

ci-test:
	@echo "Running CI test suite..."
	pytest tests/ --junitxml=reports/junit.xml --html=reports/report.html --self-contained-html -v

ci-lint:
	@echo "Running CI linting..."
	black --check .
	isort --check-only .
	flake8 . --count --select=E9,F63,F7,F82 --show-source --statistics
	mypy config/ utils/ tests/ --ignore-missing-imports

ci-security:
	@echo "Running CI security checks..."
	bandit -r . -f json -o bandit-report.json
	safety check --json --output safety-report.json

# =============================================================================
# ENVIRONMENT MANAGEMENT
# =============================================================================

env-local:
	@echo "Setting environment to local..."
	@echo "TEST_ENV=local" > .env
	@echo "BASE_URL=http://localhost:3000" >> .env
	@echo "API_URL=http://localhost:8000" >> .env
	@echo "TIMEOUT=10" >> .env
	@echo "LOG_LEVEL=DEBUG" >> .env
	@echo "Local environment configured!"

env-staging:
	@echo "Setting environment to staging..."
	@echo "TEST_ENV=staging" > .env
	@echo "BASE_URL=https://staging.example.com" >> .env
	@echo "API_URL=https://api-staging.example.com" >> .env
	@echo "TIMEOUT=30" >> .env
	@echo "LOG_LEVEL=INFO" >> .env
	@echo "Staging environment configured!"

env-production:
	@echo "Setting environment to production..."
	@echo "TEST_ENV=production" > .env
	@echo "BASE_URL=https://example.com" >> .env
	@echo "API_URL=https://api.example.com" >> .env
	@echo "TIMEOUT=60" >> .env
	@echo "LOG_LEVEL=WARNING" >> .env
	@echo "Production environment configured!"

# =============================================================================
# PLAYWRIGHT INTEGRATION HELPERS
# =============================================================================

playwright-setup:
	@echo "Setting up Playwright integration..."
	@echo "Installing Playwright..."
	pip install playwright pytest-playwright
	@echo "Installing browser binaries..."
	playwright install
	@echo "Playwright setup complete!"
	@echo "You can now run UI tests with: make test-ui"

playwright-update:
	@echo "Updating Playwright browsers..."
	playwright install --force
	@echo "Playwright browsers updated!"

# =============================================================================
# MONITORING & DEBUGGING
# =============================================================================

logs:
	@echo "Showing recent logs..."
	@tail -f logs/*.log

status:
	@echo "Framework Status:"
	@echo "Python version: $(shell python --version)"
	@echo "Pytest version: $(shell pytest --version)"
	@echo "Environment: $(shell grep TEST_ENV .env 2>/dev/null || echo 'Not configured')"
	@echo "Base URL: $(shell grep BASE_URL .env 2>/dev/null || echo 'Not configured')"

# =============================================================================
# HELPERS
# =============================================================================

check-deps:
	@echo "Checking dependency versions..."
	pip list | grep -E "(pytest|pydantic|python-dotenv)"

update-deps:
	@echo "Updating dependencies..."
	pip install --upgrade -r requirements.txt

freeze-deps:
	@echo "Freezing current dependency versions..."
	pip freeze > requirements-frozen.txt
	@echo "Dependencies frozen to requirements-frozen.txt"
