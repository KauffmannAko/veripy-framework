"""
Configuration management for the test automation framework.

This module provides:
- Environment-specific configuration loading
- Type-safe configuration using Pydantic
- Support for multiple environments (local, staging, production)
- Centralized configuration management
"""

import os
from pathlib import Path
from typing import Optional, Dict, Any
from pydantic import BaseSettings, Field
from dotenv import load_dotenv

# Load environment variables from .env file if it exists
load_dotenv()


class TestSettings(BaseSettings):
    """
    Test automation framework configuration settings.
    
    Uses Pydantic for validation and type safety.
    Environment variables take precedence over default values.
    """
    
    # Environment Configuration
    test_env: str = Field(default="staging", env="TEST_ENV")
    log_level: str = Field(default="INFO", env="LOG_LEVEL")
    
    # Application URLs
    base_url: str = Field(default="https://staging.example.com", env="BASE_URL")
    api_url: str = Field(default="https://api-staging.example.com", env="API_URL")
    
    # Test Configuration
    timeout: int = Field(default=30, env="TIMEOUT")
    retry_attempts: int = Field(default=3, env="RETRY_ATTEMPTS")
    headless: bool = Field(default=True, env="HEADLESS")
    
    # Authentication
    api_key: Optional[str] = Field(default=None, env="API_KEY")
    username: Optional[str] = Field(default=None, env="USERNAME")
    password: Optional[str] = Field(default=None, env="PASSWORD")
    
    # Database Configuration
    db_host: Optional[str] = Field(default=None, env="DB_HOST")
    db_port: Optional[int] = Field(default=None, env="DB_PORT")
    db_name: Optional[str] = Field(default=None, env="DB_NAME")
    db_user: Optional[str] = Field(default=None, env="DB_USER")
    db_password: Optional[str] = Field(default=None, env="DB_PASSWORD")
    
    # External Services
    selenium_grid_url: Optional[str] = Field(default=None, env="SELENIUM_GRID_URL")
    browserstack_username: Optional[str] = Field(default=None, env="BROWSERSTACK_USERNAME")
    browserstack_access_key: Optional[str] = Field(default=None, env="BROWSERSTACK_ACCESS_KEY")
    
    # Reporting and Output
    report_path: str = Field(default="reports", env="REPORT_PATH")
    screenshot_path: str = Field(default="screenshots", env="SCREENSHOT_PATH")
    video_path: str = Field(default="videos", env="VIDEO_PATH")
    
    # Playwright Configuration (Placeholder for future integration)
    playwright_browser: str = Field(default="chromium", env="PLAYWRIGHT_BROWSER")
    playwright_headless: bool = Field(default=True, env="PLAYWRIGHT_HEADLESS")
    playwright_viewport_width: int = Field(default=1920, env="PLAYWRIGHT_VIEWPORT_WIDTH")
    playwright_viewport_height: int = Field(default=1080, env="PLAYWRIGHT_VIEWPORT_HEIGHT")
    
    # CI/CD Configuration
    ci: bool = Field(default=False, env="CI")
    build_number: Optional[str] = Field(default=None, env="BUILD_NUMBER")
    build_url: Optional[str] = Field(default=None, env="BUILD_URL")
    
    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        case_sensitive = False
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self._ensure_directories()
    
    def _ensure_directories(self):
        """Ensure required directories exist."""
        directories = [
            self.report_path,
            self.screenshot_path,
            self.video_path
        ]
        
        for directory in directories:
            Path(directory).mkdir(parents=True, exist_ok=True)
    
    @property
    def is_production(self) -> bool:
        """Check if running in production environment."""
        return self.test_env.lower() == "production"
    
    @property
    def is_staging(self) -> bool:
        """Check if running in staging environment."""
        return self.test_env.lower() == "staging"
    
    @property
    def is_local(self) -> bool:
        """Check if running in local environment."""
        return self.test_env.lower() == "local"
    
    @property
    def is_ci(self) -> bool:
        """Check if running in CI/CD environment."""
        return self.ci
    
    def get_environment_config(self) -> Dict[str, Any]:
        """Get environment-specific configuration."""
        return {
            "environment": self.test_env,
            "base_url": self.base_url,
            "api_url": self.api_url,
            "timeout": self.timeout,
            "retry_attempts": self.retry_attempts,
            "headless": self.headless
        }
    
    def validate_configuration(self) -> bool:
        """Validate that all required configuration is present."""
        required_fields = ["base_url", "api_url"]
        
        for field in required_fields:
            if not getattr(self, field):
                raise ValueError(f"Required configuration field '{field}' is missing")
        
        return True


# Global settings instance
settings = TestSettings()


def get_settings() -> TestSettings:
    """Get the global settings instance."""
    return settings


def reload_settings() -> TestSettings:
    """Reload settings from environment variables."""
    global settings
    settings = TestSettings()
    return settings


# Environment-specific configuration presets
ENVIRONMENT_CONFIGS = {
    "local": {
        "base_url": "http://localhost:3000",
        "api_url": "http://localhost:8000",
        "timeout": 10,
        "retry_attempts": 5,
        "headless": False
    },
    "staging": {
        "base_url": "https://staging.example.com",
        "api_url": "https://api-staging.example.com",
        "timeout": 30,
        "retry_attempts": 3,
        "headless": True
    },
    "production": {
        "base_url": "https://example.com",
        "api_url": "https://api.example.com",
        "timeout": 60,
        "retry_attempts": 1,
        "headless": True
    }
}


def get_environment_config(env: str) -> Dict[str, Any]:
    """Get configuration for a specific environment."""
    return ENVIRONMENT_CONFIGS.get(env.lower(), ENVIRONMENT_CONFIGS["staging"])


if __name__ == "__main__":
    # Test configuration loading
    print(f"Current environment: {settings.test_env}")
    print(f"Base URL: {settings.base_url}")
    print(f"API URL: {settings.api_url}")
    print(f"Timeout: {settings.timeout}")
    print(f"Headless: {settings.headless}")
