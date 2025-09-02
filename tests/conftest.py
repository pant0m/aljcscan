"""Shared pytest fixtures for AljcScan testing."""

import os
import tempfile
import pytest
from unittest.mock import Mock, patch


@pytest.fixture
def temp_dir():
    """Create a temporary directory for test files."""
    with tempfile.TemporaryDirectory() as tmpdir:
        yield tmpdir


@pytest.fixture
def sample_targets_file(temp_dir):
    """Create a sample targets.txt file for testing."""
    targets_path = os.path.join(temp_dir, "targets.txt")
    with open(targets_path, "w") as f:
        f.write("https://example.com\nhttps://test.com\n")
    return targets_path


@pytest.fixture
def sample_rules_file(temp_dir):
    """Create a sample rules.txt file for testing."""
    rules_path = os.path.join(temp_dir, "rules.txt")
    with open(rules_path, "w", encoding="utf-8") as f:
        f.write("博彩\n赌博\n色情\n")
    return rules_path


@pytest.fixture
def mock_chrome_driver():
    """Mock Chrome WebDriver for testing."""
    with patch('aljcscan.Chrome') as mock_chrome:
        mock_driver = Mock()
        mock_driver.page_source = "<html><body>Test page</body></html>"
        mock_chrome.return_value = mock_driver
        yield mock_driver


@pytest.fixture
def mock_subprocess():
    """Mock subprocess for testing command execution."""
    with patch('aljcscan.subprocess.Popen') as mock_popen:
        mock_process = Mock()
        mock_process.wait.return_value = None
        mock_popen.return_value = mock_process
        yield mock_popen


@pytest.fixture
def mock_user_agent():
    """Mock UserAgent for testing."""
    with patch('aljcscan.UserAgent') as mock_ua:
        mock_ua.return_value.random = "Mozilla/5.0 (Test)"
        yield mock_ua


@pytest.fixture
def clean_test_files():
    """Clean up test result files after tests."""
    yield
    # Clean up any test artifacts
    for file in ["result.txt"]:
        if os.path.exists(file):
            os.remove(file)