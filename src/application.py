from config import AppConfig
from formatter import format_profile
from gist import update_gist
from solved_ac import get_user_data


class UserNotFoundError(Exception):
    """Raised when Solved.ac cannot find the configured user."""


def run_application(config: AppConfig) -> None:
    """
    Run the main application logic.

    Args:
        config: The application configuration.

    Raises:
        UserNotFoundError: If the configured user cannot be found on Solved.ac.
    """

    # Fetch the user data from Solved.ac
    user_data = get_user_data(config)
    if user_data is None:
        raise UserNotFoundError(f"Please check your user name: {config.user_name}")

    content = format_profile(user_data, config.user_name)
    print(content)
    update_gist(config.gist_id, config.github_token, content, config.user_name)
