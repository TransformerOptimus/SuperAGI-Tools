# SuperAGI-Tools Utilities

This directory contains utility functions to help with common issues in SuperAGI tools.

## Marketplace Helper

The `marketplace_helper.py` module provides utilities for safely handling marketplace tool files.

### Functions

#### `safe_remove_file(file_path)`
Safely removes a file, handling the FileNotFoundError that can occur when the file doesn't exist.

**Usage:**
```python
from utils.marketplace_helper import safe_remove_file

safe_remove_file('path/to/tool.zip')
```

#### `ensure_directory_exists(directory_path)`
Creates a directory if it doesn't exist.

**Usage:**
```python
from utils.marketplace_helper import ensure_directory_exists

ensure_directory_exists('superagi/tools/marketplace_tools')
```

#### `cleanup_marketplace_files(tool_folder, zip_file_name='tool.zip')`
Safely cleans up marketplace tool zip files.

**Usage:**
```python
from utils.marketplace_helper import cleanup_marketplace_files

cleanup_marketplace_files('superagi/tools/marketplace_tools')
```

## Fixing Issue #21

This utility addresses the FileNotFoundError issue in marketplace tool downloads. 

### The Problem
When downloading marketplace tools, if the zip file doesn't exist or was already removed, the tool_manager crashes with:
```
FileNotFoundError: [Errno 2] No such file or directory: 'superagi/tools/marketplace_tools/tool.zip'
```

### The Solution
Use `safe_remove_file()` instead of `os.remove()` to handle missing files gracefully.

### Integration Example
Replace this:
```python
os.remove(tool_zip_file_path)
```

With this:
```python
from utils.marketplace_helper import safe_remove_file
safe_remove_file(tool_zip_file_path)
```
