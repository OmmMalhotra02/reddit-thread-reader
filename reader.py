import os
import requests
import requests.auth

CLIENT_ID = os.getenv("REDDIT_CLIENT_ID")
CLIENT_SECRET = os.getenv("REDDIT_CLIENT_SECRET")
USER_AGENT = "macos:personal-thread-reader:v1.0.0 (by /u/MrPerfectionist_007)"


def get_access_token():
    auth = requests.auth.HTTPBasicAuth(CLIENT_ID, CLIENT_SECRET)
    data = {"grant_type": "client_credentials"}
    headers = {"User-Agent": USER_AGENT}
    res = requests.post(
        "https://reddit.com",
        auth=auth,
        data=data,
        headers=headers,
        timeout=10,
    )
    res.raise_for_status()
    return res.json()["access_token"]


def fetch_thread(subreddit: str, post_id: str):
    token = get_access_token()
    headers = {
        "Authorization": f"bearer {token}",
        "User-Agent": USER_AGENT,
    }
    url = f"https://reddit.com{subreddit}/comments/{post_id}"
    res = requests.get(url, headers=headers, params={"limit": 50}, timeout=10)
    res.raise_for_status()
    return res.json()


if __name__ == "__main__":
    print("Personal read-only Reddit thread utility.")
