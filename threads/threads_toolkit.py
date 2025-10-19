from abc import ABC
from typing import List

from superagi.tools.base_tool import BaseToolkit, BaseTool
from threads_post_tool import ThreadsPostTool


class ThreadsToolkit(BaseToolkit, ABC):
    name: str = "Threads Toolkit"
    description: str = "Toolkit containing tools for performing Threads operations"

    def get_tools(self) -> List[BaseTool]:
        return [ThreadsPostTool()]

    def get_env_keys(self) -> List[str]:
        return [
            "THREADS_ACCESS_TOKEN",
            "THREADS_USER_ID"
        ]
