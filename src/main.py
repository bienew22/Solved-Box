from application import UserNotFoundError, run_application
from config import load_config


def main() -> None:
    try:
        # Load the application environment variables
        config = load_config()

        # Run the main Logic
        run_application(config)
    except (ValueError, UserNotFoundError) as error:
        print(error)
        exit(1)


if __name__ == "__main__":
    main()
