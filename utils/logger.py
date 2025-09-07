"""
Logging utilities for the test automation framework.

This module provides:
- Centralized logging configuration
- Different log levels for different environments
- Structured logging for better debugging
- Log rotation and file management
"""

import os
import logging
import logging.handlers
from pathlib import Path
from typing import Optional
from datetime import datetime


class TestLogger:
    """
    Centralized logging configuration for test automation.
    
    Provides different logging levels and handlers based on environment.
    """
    
    def __init__(self, name: str = "test_automation", level: str = "INFO"):
        self.name = name
        self.level = getattr(logging, level.upper())
        self.logger = self._setup_logger()
    
    def _setup_logger(self) -> logging.Logger:
        """Set up the logger with appropriate handlers and formatters."""
        logger = logging.getLogger(self.name)
        logger.setLevel(self.level)
        
        # Prevent duplicate handlers
        if logger.handlers:
            return logger
        
        # Console handler
        console_handler = logging.StreamHandler()
        console_handler.setLevel(self.level)
        console_formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            datefmt='%Y-%m-%d %H:%M:%S'
        )
        console_handler.setFormatter(console_formatter)
        logger.addHandler(console_handler)
        
        # File handler with rotation
        log_dir = Path("logs")
        log_dir.mkdir(exist_ok=True)
        
        log_file = log_dir / f"{self.name}_{datetime.now().strftime('%Y%m%d')}.log"
        file_handler = logging.handlers.RotatingFileHandler(
            log_file,
            maxBytes=10*1024*1024,  # 10MB
            backupCount=5
        )
        file_handler.setLevel(self.level)
        file_formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(funcName)s:%(lineno)d - %(message)s',
            datefmt='%Y-%m-%d %H:%M:%S'
        )
        file_handler.setFormatter(file_formatter)
        logger.addHandler(file_handler)
        
        return logger
    
    def debug(self, message: str):
        """Log debug message."""
        self.logger.debug(message)
    
    def info(self, message: str):
        """Log info message."""
        self.logger.info(message)
    
    def warning(self, message: str):
        """Log warning message."""
        self.logger.warning(message)
    
    def error(self, message: str):
        """Log error message."""
        self.logger.error(message)
    
    def critical(self, message: str):
        """Log critical message."""
        self.logger.critical(message)
    
    def log_test_start(self, test_name: str, test_file: str):
        """Log test start information."""
        self.info(f"Starting test: {test_name} from {test_file}")
    
    def log_test_end(self, test_name: str, status: str, duration: float = None):
        """Log test end information."""
        duration_str = f" (Duration: {duration:.2f}s)" if duration else ""
        self.info(f"Test {test_name} completed with status: {status}{duration_str}")
    
    def log_step(self, step_name: str, details: str = None):
        """Log test step information."""
        message = f"Step: {step_name}"
        if details:
            message += f" - {details}"
        self.info(message)
    
    def log_assertion(self, assertion_type: str, expected: str, actual: str, status: str):
        """Log assertion results."""
        self.info(f"Assertion: {assertion_type} - Expected: {expected}, Actual: {actual}, Status: {status}")


def get_logger(name: str = "test_automation", level: str = None) -> TestLogger:
    """
    Get a logger instance with the specified name and level.
    
    Args:
        name: Logger name
        level: Log level (defaults to environment variable LOG_LEVEL or INFO)
    
    Returns:
        TestLogger instance
    """
    if level is None:
        level = os.getenv('LOG_LEVEL', 'INFO')
    
    return TestLogger(name, level)


# Global logger instance
logger = get_logger()


def setup_test_logging(test_name: str, log_level: str = "INFO") -> TestLogger:
    """
    Set up logging for a specific test.
    
    Args:
        test_name: Name of the test
        log_level: Log level for the test
    
    Returns:
        TestLogger instance configured for the test
    """
    return get_logger(f"test.{test_name}", log_level)


if __name__ == "__main__":
    # Test logging functionality
    test_logger = get_logger("test_example")
    test_logger.info("Logger setup test")
    test_logger.log_test_start("Sample Test", "test_sample.py")
    test_logger.log_step("Setup", "Initializing test data")
    test_logger.log_assertion("Equal", "Expected Value", "Actual Value", "PASS")
    test_logger.log_test_end("Sample Test", "PASS", 1.25)
