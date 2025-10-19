<p align=center>
<a href="https://superagi.co"><img src=https://superagi.co/wp-content/uploads/2023/05/SuperAGI_icon.png></a>
</p>

# Threads Toolkit for SuperAGI

The Threads Toolkit allows SuperAGI agents to post content to Meta's Threads platform.

## ⚙️ Installation

### � **Setting Up of SuperAGI**

Set up the SuperAGI by following the instructions given (https://github.com/TransformerOptimus/SuperAGI/blob/main/README.MD)

### **Setting up Threads API**

1. Go to [Meta for Developers](https://developers.facebook.com/)
2. Create a new app or use an existing one
3. Add Threads API to your app
4. Generate an access token with appropriate permissions
5. Get your Threads User ID by calling: `GET https://graph.threads.net/v1.0/me`

## Running Threads Toolkit

1. **Installation:**
   - Add this toolkit from the SuperAGI marketplace
   - Install the required Python packages:
```
pip install -r requirements.txt
```

2. **Configuration:**
   - Add the following configuration keys in SuperAGI:
     - `THREADS_ACCESS_TOKEN` - Your Threads API access token
     - `THREADS_USER_ID` - Your Threads user ID

3. **Usage:**
   - The toolkit allows you to post text content with optional media attachments to Threads
   - Simply ask your agent to post content to Threads

## Example Usage

```python
from threads_post_tool import ThreadsPostTool

# Create a tool instance
threads_tool = ThreadsPostTool()

# Post text content
result = threads_tool._execute(content="Hello from SuperAGI!")

# Post with media
result = threads_tool._execute(
    content="Check out this image!",
    media_url="https://example.com/image.jpg"
)
