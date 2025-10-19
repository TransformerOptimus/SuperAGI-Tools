import requests
from typing import Type, Optional
from pydantic import BaseModel, Field
from superagi.tools.base_tool import BaseTool


class ThreadsPostSchema(BaseModel):
    content: str = Field(
        ...,
        description="The text content to post on Threads. Can include hashtags and mentions.",
    )
    media_url: Optional[str] = Field(
        None,
        description="Optional URL of an image or video to attach to the post. Leave empty for text-only posts.",
    )


class ThreadsPostTool(BaseTool):
    """
    Threads Post tool

    Attributes:
        name : The name.
        description : The description.
        args_schema : The args schema.
    """
    
    name = "ThreadsPost"
    description = (
        "A tool for posting content to Threads. "
        "Supports text posts with optional image or video attachments. "
        "Input should include the post content and optionally a media URL."
    )
    args_schema: Type[ThreadsPostSchema] = ThreadsPostSchema

    class Config:
        arbitrary_types_allowed = True

    def _execute(self, content: str, media_url: Optional[str] = None) -> str:
        """
        Execute the Threads post tool.

        Args:
            content: The text content for the post
            media_url: Optional URL for media attachment

        Returns:
            Success message with post ID or error description.
        """
        try:
            # Get API credentials from tool config
            access_token = self.get_tool_config("THREADS_ACCESS_TOKEN")
            user_id = self.get_tool_config("THREADS_USER_ID")
            
            if not access_token or not user_id:
                return "Error: Missing Threads API credentials. Please configure THREADS_ACCESS_TOKEN and THREADS_USER_ID."
            
            # Build the API endpoint
            api_url = f"https://graph.threads.net/v1.0/{user_id}/threads"
            
            # Prepare the post data
            post_data = {
                "text": content,
                "access_token": access_token
            }
            
            # Add media if provided
            if media_url:
                post_data["media_type"] = "IMAGE"
                post_data["media_url"] = media_url
            
            # Create a container for the post
            response = requests.post(api_url, data=post_data)
            
            if response.status_code == 200:
                container_id = response.json().get("id")
                
                # Publish the container
                publish_url = f"https://graph.threads.net/v1.0/{user_id}/threads_publish"
                publish_data = {
                    "creation_id": container_id,
                    "access_token": access_token
                }
                
                publish_response = requests.post(publish_url, data=publish_data)
                
                if publish_response.status_code == 200:
                    post_id = publish_response.json().get("id")
                    return f"Success! Post published to Threads. Post ID: {post_id}"
                else:
                    return f"Error publishing post: {publish_response.text}"
            else:
                return f"Error creating post container: {response.text}"
                
        except Exception as error:
            return f"Error: Unable to post to Threads - {str(error)}"
