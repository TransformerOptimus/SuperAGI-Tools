import pytest
from threads_toolkit import ThreadsToolkit
from threads_post_tool import ThreadsPostTool


def test_threads_toolkit_properties():
    toolkit = ThreadsToolkit()
    assert toolkit.name == "Threads Toolkit"
    assert toolkit.description == "Toolkit containing tools for performing Threads operations"


def test_get_tools():
    toolkit = ThreadsToolkit()
    tools = toolkit.get_tools()
    assert isinstance(tools, list)
    assert len(tools) == 1
    assert isinstance(tools[0], ThreadsPostTool)


def test_get_env_keys():
    toolkit = ThreadsToolkit()
    keys = toolkit.get_env_keys()
    assert isinstance(keys, list)
    assert len(keys) == 2
    assert keys == ["THREADS_ACCESS_TOKEN", "THREADS_USER_ID"]
