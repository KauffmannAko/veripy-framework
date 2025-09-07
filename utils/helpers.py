"""
Helper utilities for the test automation framework.

This module provides:
- Common test utilities and helper functions
- Data generation helpers
- File and path utilities
- Validation helpers
"""

import os
import json
import yaml
import random
import string
from pathlib import Path
from typing import Any, Dict, List, Optional, Union
from datetime import datetime, timedelta
import time


def generate_random_string(length: int = 8, include_special: bool = False) -> str:
    """
    Generate a random string of specified length.
    
    Args:
        length: Length of the string to generate
        include_special: Whether to include special characters
    
    Returns:
        Random string
    """
    chars = string.ascii_letters + string.digits
    if include_special:
        chars += string.punctuation
    
    return ''.join(random.choice(chars) for _ in range(length))


def generate_random_email(domain: str = "example.com") -> str:
    """
    Generate a random email address.
    
    Args:
        domain: Domain for the email address
    
    Returns:
        Random email address
    """
    username = generate_random_string(8)
    return f"{username}@{domain}"


def generate_random_phone() -> str:
    """Generate a random phone number."""
    return f"+1{random.randint(100, 999)}{random.randint(100, 999)}{random.randint(1000, 9999)}"


def generate_test_data(data_type: str, **kwargs) -> Any:
    """
    Generate test data based on type.
    
    Args:
        data_type: Type of data to generate
        **kwargs: Additional parameters for data generation
    
    Returns:
        Generated test data
    """
    generators = {
        'string': lambda: generate_random_string(kwargs.get('length', 8)),
        'email': lambda: generate_random_email(kwargs.get('domain', 'example.com')),
        'phone': lambda: generate_random_phone(),
        'number': lambda: random.randint(kwargs.get('min', 1), kwargs.get('max', 100)),
        'float': lambda: round(random.uniform(kwargs.get('min', 0), kwargs.get('max', 100)), 2),
        'date': lambda: datetime.now() + timedelta(days=random.randint(-365, 365)),
        'boolean': lambda: random.choice([True, False]),
        'list': lambda: [generate_test_data(kwargs.get('item_type', 'string')) for _ in range(kwargs.get('size', 3))],
        'dict': lambda: {generate_random_string(5): generate_test_data('string') for _ in range(kwargs.get('size', 3))}
    }
    
    generator = generators.get(data_type)
    if generator:
        return generator()
    
    raise ValueError(f"Unknown data type: {data_type}")


def load_json_file(file_path: Union[str, Path]) -> Dict[str, Any]:
    """
    Load JSON file and return its contents.
    
    Args:
        file_path: Path to the JSON file
    
    Returns:
        Dictionary containing JSON data
    """
    file_path = Path(file_path)
    
    if not file_path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")
    
    with open(file_path, 'r', encoding='utf-8') as file:
        return json.load(file)


def save_json_file(data: Dict[str, Any], file_path: Union[str, Path], indent: int = 2) -> None:
    """
    Save data to JSON file.
    
    Args:
        data: Data to save
        file_path: Path to save the file
        indent: JSON indentation
    """
    file_path = Path(file_path)
    file_path.parent.mkdir(parents=True, exist_ok=True)
    
    with open(file_path, 'w', encoding='utf-8') as file:
        json.dump(data, file, indent=indent, ensure_ascii=False)


def load_yaml_file(file_path: Union[str, Path]) -> Dict[str, Any]:
    """
    Load YAML file and return its contents.
    
    Args:
        file_path: Path to the YAML file
    
    Returns:
        Dictionary containing YAML data
    """
    file_path = Path(file_path)
    
    if not file_path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")
    
    with open(file_path, 'r', encoding='utf-8') as file:
        return yaml.safe_load(file)


def save_yaml_file(data: Dict[str, Any], file_path: Union[str, Path]) -> None:
    """
    Save data to YAML file.
    
    Args:
        data: Data to save
        file_path: Path to save the file
    """
    file_path = Path(file_path)
    file_path.parent.mkdir(parents=True, exist_ok=True)
    
    with open(file_path, 'w', encoding='utf-8') as file:
        yaml.dump(data, file, default_flow_style=False, allow_unicode=True)


def ensure_directory_exists(directory_path: Union[str, Path]) -> Path:
    """
    Ensure directory exists, create if it doesn't.
    
    Args:
        directory_path: Path to the directory
    
    Returns:
        Path object for the directory
    """
    directory_path = Path(directory_path)
    directory_path.mkdir(parents=True, exist_ok=True)
    return directory_path


def get_file_size(file_path: Union[str, Path]) -> int:
    """
    Get file size in bytes.
    
    Args:
        file_path: Path to the file
    
    Returns:
        File size in bytes
    """
    file_path = Path(file_path)
    
    if not file_path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")
    
    return file_path.stat().st_size


def wait_for_condition(condition_func, timeout: int = 30, interval: float = 0.5, **kwargs) -> bool:
    """
    Wait for a condition to be met.
    
    Args:
        condition_func: Function that returns True when condition is met
        timeout: Maximum time to wait in seconds
        interval: Time between condition checks in seconds
        **kwargs: Arguments to pass to condition function
    
    Returns:
        True if condition was met, False if timeout occurred
    """
    start_time = datetime.now()
    end_time = start_time + timedelta(seconds=timeout)
    
    while datetime.now() < end_time:
        try:
            if condition_func(**kwargs):
                return True
        except Exception:
            pass
        
        time.sleep(interval)
    
    return False


def retry_operation(operation_func, max_attempts: int = 3, delay: float = 1.0, **kwargs) -> Any:
    """
    Retry an operation with exponential backoff.
    
    Args:
        operation_func: Function to retry
        max_attempts: Maximum number of attempts
        delay: Initial delay between attempts
        **kwargs: Arguments to pass to operation function
    
    Returns:
        Result of the operation
    
    Raises:
        Exception: Last exception if all attempts fail
    """
    last_exception = None
    
    for attempt in range(max_attempts):
        try:
            return operation_func(**kwargs)
        except Exception as e:
            last_exception = e
            if attempt < max_attempts - 1:
                time.sleep(delay * (2 ** attempt))  # Exponential backoff
    
    raise last_exception


def validate_required_fields(data: Dict[str, Any], required_fields: List[str]) -> bool:
    """
    Validate that required fields are present in data.
    
    Args:
        data: Dictionary to validate
        required_fields: List of required field names
    
    Returns:
        True if all required fields are present
    
    Raises:
        ValueError: If required fields are missing
    """
    missing_fields = [field for field in required_fields if field not in data or data[field] is None]
    
    if missing_fields:
        raise ValueError(f"Missing required fields: {missing_fields}")
    
    return True


def deep_merge(dict1: Dict[str, Any], dict2: Dict[str, Any]) -> Dict[str, Any]:
    """
    Deep merge two dictionaries.
    
    Args:
        dict1: First dictionary
        dict2: Second dictionary
    
    Returns:
        Merged dictionary
    """
    result = dict1.copy()
    
    for key, value in dict2.items():
        if key in result and isinstance(result[key], dict) and isinstance(value, dict):
            result[key] = deep_merge(result[key], value)
        else:
            result[key] = value
    
    return result


def format_duration(seconds: float) -> str:
    """
    Format duration in human-readable format.
    
    Args:
        seconds: Duration in seconds
    
    Returns:
        Formatted duration string
    """
    if seconds < 60:
        return f"{seconds:.2f}s"
    elif seconds < 3600:
        minutes = int(seconds // 60)
        remaining_seconds = seconds % 60
        return f"{minutes}m {remaining_seconds:.2f}s"
    else:
        hours = int(seconds // 3600)
        remaining_minutes = int((seconds % 3600) // 60)
        remaining_seconds = seconds % 60
        return f"{hours}h {remaining_minutes}m {remaining_seconds:.2f}s"


def sanitize_filename(filename: str) -> str:
    """
    Sanitize filename for safe file system usage.
    
    Args:
        filename: Original filename
    
    Returns:
        Sanitized filename
    """
    # Replace invalid characters
    invalid_chars = '<>:"/\\|?*'
    for char in invalid_chars:
        filename = filename.replace(char, '_')
    
    # Remove leading/trailing spaces and dots
    filename = filename.strip(' .')
    
    # Ensure filename is not empty
    if not filename:
        filename = "unnamed_file"
    
    return filename


if __name__ == "__main__":
    # Test utility functions
    print(f"Random string: {generate_random_string(10)}")
    print(f"Random email: {generate_random_email()}")
    print(f"Random phone: {generate_random_phone()}")
    print(f"Test data: {generate_test_data('dict', size=2)}")
    
    # Test file operations
    test_dir = ensure_directory_exists("test_output")
    test_file = test_dir / "test_data.json"
    
    test_data = {"name": "Test", "value": 123}
    save_json_file(test_data, test_file)
    
    loaded_data = load_json_file(test_file)
    print(f"Loaded data: {loaded_data}")
    
    # Cleanup
    test_file.unlink()
    test_dir.rmdir()
