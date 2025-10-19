import pytest
import os
import tempfile
from unittest.mock import patch, Mock
from utils.marketplace_helper import safe_remove_file, ensure_directory_exists, cleanup_marketplace_files


class TestMarketplaceHelper:
    def setup_method(self):
        """
        Set up the test fixture.

        This method is called before each test method is executed to prepare the test environment.

        Returns:
            None
        """
        self.test_dir = tempfile.mkdtemp()
        self.test_file = os.path.join(self.test_dir, "test.txt")

    def teardown_method(self):
        """
        Clean up after test execution.

        Returns:
            None
        """
        if os.path.exists(self.test_file):
            os.remove(self.test_file)
        if os.path.exists(self.test_dir):
            os.rmdir(self.test_dir)

    def test_safe_remove_file_existing(self):
        """
        Test the `safe_remove_file` function with an existing file.

        It should remove the file and return True.

        Returns:
            None
        """
        with open(self.test_file, 'w') as f:
            f.write("test content")
        
        result = safe_remove_file(self.test_file)
        
        assert result is True
        assert not os.path.exists(self.test_file)

    def test_safe_remove_file_nonexistent(self):
        """
        Test the `safe_remove_file` function with a nonexistent file.

        It should handle the missing file gracefully and return True.

        Returns:
            None
        """
        nonexistent_file = os.path.join(self.test_dir, "nonexistent.txt")
        
        result = safe_remove_file(nonexistent_file)
        
        assert result is True

    @patch('utils.marketplace_helper.os.remove')
    def test_safe_remove_file_error(self, mock_remove):
        """
        Test the `safe_remove_file` function when an error occurs.

        It should catch the exception and return False.

        Returns:
            None
        """
        with open(self.test_file, 'w') as f:
            f.write("test")
        
        mock_remove.side_effect = PermissionError("Permission denied")
        
        result = safe_remove_file(self.test_file)
        
        assert result is False

    def test_ensure_directory_exists_new(self):
        """
        Test the `ensure_directory_exists` function with a new directory.

        It should create the directory and return True.

        Returns:
            None
        """
        new_dir = os.path.join(self.test_dir, "new_folder")
        
        result = ensure_directory_exists(new_dir)
        
        assert result is True
        assert os.path.exists(new_dir)
        
        os.rmdir(new_dir)

    def test_ensure_directory_exists_existing(self):
        """
        Test the `ensure_directory_exists` function with an existing directory.

        It should return True without error.

        Returns:
            None
        """
        result = ensure_directory_exists(self.test_dir)
        
        assert result is True
        assert os.path.exists(self.test_dir)

    def test_cleanup_marketplace_files(self):
        """
        Test the `cleanup_marketplace_files` function.

        It should remove the zip file if it exists.

        Returns:
            None
        """
        zip_file = os.path.join(self.test_dir, "tool.zip")
        with open(zip_file, 'w') as f:
            f.write("fake zip content")
        
        result = cleanup_marketplace_files(self.test_dir)
        
        assert result is True
        assert not os.path.exists(zip_file)

    def test_cleanup_marketplace_files_missing(self):
        """
        Test the `cleanup_marketplace_files` function with missing zip file.

        It should handle the missing file gracefully.

        Returns:
            None
        """
        result = cleanup_marketplace_files(self.test_dir)
        
        assert result is True
