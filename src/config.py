import os
from dataclasses import dataclass
from typing import Mapping


@dataclass(frozen=True)
class AppConfig:
    user_name: str          # 사용자 이름 / 백준 아이디
    github_token: str       # GitHub Personal Access Token
    gist_id: str            # GitHub Gist ID
    client_id: str          # Solved.ac API Client ID
    client_secret: str      # Solved.ac API Client Secret


def load_config(environ: Mapping[str, str] | None = None) -> AppConfig:
    """
    Load the application configuration from environment variables.

    Args:
        environ: Optional mapping of environment variables. If None, os.environ is used.

    Returns:
        AppConfig: The loaded application configuration.

    Raises:
        ValueError: If any required environment variable is missing.
    """
    
    values = os.environ if environ is None else environ
    required_names = ("USER_NAME", "GH_TOKEN", "GIST_ID", "CLIENT_ID", "CLIENT_SECRET")
    missing = [name for name in required_names if not values.get(name)]
    if missing:
        raise ValueError(
            "Missing required environment variables: " + ", ".join(missing)
        )

    return AppConfig(
        user_name=values["USER_NAME"],
        github_token=values["GH_TOKEN"],
        gist_id=values["GIST_ID"],
        client_id=values["CLIENT_ID"],
        client_secret=values["CLIENT_SECRET"],
    )
