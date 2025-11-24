import requests
class SimpleAPIClient:
    """
    A simple API client to interact with JSONPlaceholder API.
    """
    def __init__(self, base_url="https://jsonplaceholder.typicode.com"):
        # Base URL of the API
        self.base_url = base_url
    def get_posts(self, post_id=None):
        """
        Fetch posts from the API.
        If post_id is provided, fetch a specific post.
        Otherwise, fetch all posts.
        """
        url = f"{self.base_url}/posts"
        if post_id:
            url += f"/{post_id}"
        response = requests.get(url)
        if response.status_code == 200:
            return response.json()  # Return JSON data
        else:
            return {"error": f"Failed to fetch posts. Status code: {response.status_code}"}
    def create_post(self, title, body, user_id=1):
        """
        Create a new post using the API.
        """
        url = f"{self.base_url}/posts"
        payload = {
            "title": title,
            "body": body,
            "userId": user_id
        }
        response = requests.post(url, json=payload)
        if response.status_code in [200, 201]:
            return response.json()  # Return created post info
        else:
            return {"error": f"Failed to create post. Status code: {response.status_code}"}
if __name__ == "__main__":
    client = SimpleAPIClient()
    # Fetch all posts
    all_posts = client.get_posts()
    print("All Posts:", all_posts[:2])  # Show only first 2 posts for brevity
    # Fetch a specific post
    post = client.get_posts(post_id=1)
    print("\nPost 1:", post
    # Create a new post
    new_post = client.create_post(title="My New Post", body="This is the body of my new post.")
    print("\nCreated Post:", new_post)
