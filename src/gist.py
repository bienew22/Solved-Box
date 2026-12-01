import requests


def update_gist(
    gist_id: str, github_token: str, content: str, user_name: str
) -> None:
    url = f"https://api.github.com/gists/{gist_id}"
    headers = {
        "Accept": "application/vnd.github+json",
        "Authorization": f"Bearer {github_token}",
    }
    response = requests.get(url, headers=headers)
    if response.status_code != 200:
        raise RuntimeError(
            f"Failed to get gist: {response.status_code} {response.text}"
        )

    gist = response.json()
    file_name = list(gist["files"].keys())[0]
    data = {
        "files": {
            file_name: {
                "filename": f"{user_name}'s solved.ac profile",
                "content": content,
            }
        }
    }
    response = requests.patch(url, headers=headers, json=data)
    if response.status_code != 200:
        raise RuntimeError("Failed to update gist")
