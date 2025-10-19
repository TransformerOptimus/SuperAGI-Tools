import os
import logging

logger = logging.getLogger(__name__)


def safe_remove_file(file_path):
    """
    Safely remove a file, handling the case when it doesn't exist.
    
    Args:
        file_path: Path to the file to remove
        
    Returns:
        True if file was removed or didn't exist, False if error occurred
    """
    try:
        if os.path.exists(file_path):
            os.remove(file_path)
            logger.info(f"Successfully removed file: {file_path}")
        else:
            logger.warning(f"File not found, skipping removal: {file_path}")
        return True
    except Exception as e:
        logger.error(f"Error removing file {file_path}: {str(e)}")
        return False


def ensure_directory_exists(directory_path):
    """
    Ensure a directory exists, create it if it doesn't.
    
    Args:
        directory_path: Path to the directory
        
    Returns:
        True if directory exists or was created, False otherwise
    """
    try:
        if not os.path.exists(directory_path):
            os.makedirs(directory_path)
            logger.info(f"Created directory: {directory_path}")
        return True
    except Exception as e:
        logger.error(f"Error creating directory {directory_path}: {str(e)}")
        return False


def cleanup_marketplace_files(tool_folder, zip_file_name="tool.zip"):
    """
    Clean up marketplace tool files safely.
    
    Args:
        tool_folder: Path to the tool folder
        zip_file_name: Name of the zip file to remove
        
    Returns:
        True if cleanup was successful, False otherwise
    """
    try:
        zip_file_path = os.path.join(tool_folder, zip_file_name)
        return safe_remove_file(zip_file_path)
    except Exception as e:
        logger.error(f"Error during marketplace cleanup: {str(e)}")
        return False
