import pytest
from unittest.mock import Mock, patch
from threads_post_tool import ThreadsPostTool, ThreadsPostSchema


class TestThreadsPostTool:
    def setup_method(self):
        """
        Set up the test fixture.

        This method is called before each test method is executed to prepare the test environment.

        Returns:
            None
        """
        self.tool = ThreadsPostTool()
        self.tool.get_tool_config = Mock(side_effect=lambda key: {
            "THREADS_ACCESS_TOKEN": "test_token_123",
            "THREADS_USER_ID": "test_user_456"
        }.get(key))

    @patch('threads_post_tool.requests.post')
    def test_successful_text_post(self, mock_post):
        """
        Test the `_execute` method of the `ThreadsPostTool` class for successful text post.

        It should return a success message with the post ID.

        Returns:
            None
        """
        mock_container_response = Mock()
        mock_container_response.status_code = 200
        mock_container_response.json.return_value = {"id": "container_123"}
        
        mock_publish_response = Mock()
        mock_publish_response.status_code = 200
        mock_publish_response.json.return_value = {"id": "post_789"}
        
        mock_post.side_effect = [mock_container_response, mock_publish_response]
        
        result = self.tool._execute(content="Hello, Threads!")
        
        assert "Success" in result
        assert "post_789" in result
        assert mock_post.call_count == 2

    @patch('threads_post_tool.requests.post')
    def test_post_with_media(self, mock_post):
        """
        Test the `_execute` method of the `ThreadsPostTool` class for post with media.

        It should include media_url in the API request.

        Returns:
            None
        """
        mock_container_response = Mock()
        mock_container_response.status_code = 200
        mock_container_response.json.return_value = {"id": "container_456"}
        
        mock_publish_response = Mock()
        mock_publish_response.status_code = 200
        mock_publish_response.json.return_value = {"id": "post_999"}
        
        mock_post.side_effect = [mock_container_response, mock_publish_response]
        
        result = self.tool._execute(
            content="Check this out!",
            media_url="https://example.com/image.jpg"
        )
        
        assert "Success" in result
        first_call_data = mock_post.call_args_list[0][1]['data']
        assert 'media_url' in first_call_data
        assert first_call_data['media_url'] == "https://example.com/image.jpg"

    @patch('threads_post_tool.requests.post')
    def test_container_creation_failure(self, mock_post):
        """
        Test the `_execute` method of the `ThreadsPostTool` class when container creation fails.

        It should return an error message.

        Returns:
            None
        """
        mock_response = Mock()
        mock_response.status_code = 400
        mock_response.text = "Invalid request parameters"
        
        mock_post.return_value = mock_response
        
        result = self.tool._execute(content="This should fail")
        
        assert "Error creating post container" in result

    @patch('threads_post_tool.requests.post')
    def test_publish_failure(self, mock_post):
        """
        Test the `_execute` method of the `ThreadsPostTool` class when publishing fails.

        It should return an error message.

        Returns:
            None
        """
        mock_container_response = Mock()
        mock_container_response.status_code = 200
        mock_container_response.json.return_value = {"id": "container_789"}
        
        mock_publish_response = Mock()
        mock_publish_response.status_code = 500
        mock_publish_response.text = "Internal server error"
        
        mock_post.side_effect = [mock_container_response, mock_publish_response]
        
        result = self.tool._execute(content="Publish fail test")
        
        assert "Error publishing post" in result

    def test_missing_credentials(self):
        """
        Test the `_execute` method of the `ThreadsPostTool` class with missing credentials.

        It should return an error message.

        Returns:
            None
        """
        self.tool.get_tool_config = Mock(return_value=None)
        
        result = self.tool._execute(content="No credentials test")
        
        assert "Missing Threads API credentials" in result

    @patch('threads_post_tool.requests.post')
    def test_exception_handling(self, mock_post):
        """
        Test the `_execute` method of the `ThreadsPostTool` class with exception.

        It should catch and return an error message.

        Returns:
            None
        """
        mock_post.side_effect = Exception("Network timeout")
        
        result = self.tool._execute(content="Exception test")
        
        assert "Error: Unable to post to Threads" in result
        assert "Network timeout" in result
