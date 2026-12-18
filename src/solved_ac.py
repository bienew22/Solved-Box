import requests

from models import UserProfile
from config import AppConfig


def get_user_data(config: AppConfig) -> UserProfile | None:
    """
    Fetch a user's profile and streak from Solved.ac.

    Args:
        config (AppConfig): The application configuration containing the user name.

    Returns:
        UserProfile | None: The user's profile if found, otherwise None.
    """

    headers = {
        "x-client-id": config.client_id,
        "x-client-secret": config.client_secret
    }

    # Fetch the user's profile by boj handle
    url = f"https://solved.ac/api/v4/users/{config.user_name}"
    response = requests.get(url, headers=headers)

    if response.status_code != 200:
        return None

    user_data = response.json()

    url = f"https://solved.ac/api/v4/rankings/users/search?q={config.user_name}&sort=rating"
    response = requests.get(url, headers=headers)

    if response.status_code != 200:
        return None

    ranking_data = response.json()

    profile = UserProfile()
    profile.streak = str(user_data["currentStreak"]).strip()
    profile.solved = str(user_data["solvedCount"]).strip()
    profile.rank = ranking_data['exact']["rank"]
    profile.tier = num_to_tier(user_data["tier"]).strip()

    # 추정
    # class(취득), plus(+), star(*), starPlus(?), stars(?) (이렇게 상태가 존재)
    # class : class 등급 값이 존재 (1, 2, 3...)
    #       - 필수 문제 50% 해결
    # plus : classPlus 값이 T
    #       - 3 클래스 이상 부터 해당하는 모든 카테고리의 문제 50% 이상 해결
    # star : classStar 값이 T
    #       - 필수 문제 모두 해결
    # starPlus : classPlus & classStar 값이 T
    #       - plus 조건과 start 모두 만족
    # stars : classStars 값이 T 
    #       - 해당 클래스의 모든 문제 올 solve
    profile.classValue = (
        str(user_data["class"])
        + (
            "☆☆" if user_data["classStars"]
            else ("☆" if user_data["classStar"] else "")
            + ("+" if user_data["classPlus"] else "")
        )
    )

    # 임시 비활성화 : 아직 아레나 티어 관련 정보가 완전히 구현되지 않음.
    profile.arena = "Unrated"
    #profile.arena = num_to_arena_tier(
    #    user_data["arenaTier"], user_data["arenaRating"]
    #).strip()

    profile.rating = user_data["rating"]

    profile.need_rating, profile.now_rating = get_need_rating(
        user_data["tier"], profile.rating
    )

    return profile


def num_to_tier(num: int) -> str:
    value = {4: "I", 3: "II", 2: "III", 1: "IV", 0: "V"}
    tier = {
        0: "🟫Bronze",
        1: "⬜Silver",
        2: "🟨Gold",
        3: "🟩Platinum",
        4: "🟦Diamond",
        5: "🟥Ruby",
    }

    if num == 0:
        return "⬛Unrated"
    if num == 31:
        return "🟪Master"
    return tier[(num - 1) // 5] + " " + value[(num - 1) % 5]


def num_to_arena_tier(num: int, rating: int) -> str:
    arena_tiers = {
        0: "Unrated",
        1: "C",
        2: "C+",
        3: "B",
        4: "B+",
        5: "A",
        6: "A+",
        7: "S",
        8: "S+",
        9: "SS",
        10: "SS+",
        11: "SSS",
        12: "SSS+",
        13: "X",
    }
    if num == 0:
        return arena_tiers[num]
    return f"{arena_tiers[num]} ({rating})"


def get_need_rating(tier: int, now_rating: int) -> tuple[int, int]:
    rating_thresholds = [
        0, 30, 60, 90, 120, 150,
        200, 300, 400, 500, 650,
        800, 950, 1100, 1250, 1400,
        1600, 1750, 1900, 2000, 2100,
        2200, 2300, 2400, 2500, 2600,
        2700, 2800, 2850, 2900, 2950,
        3000, 3000,
    ]
    need_rating = rating_thresholds[tier + 1] - rating_thresholds[tier]
    current_tier_rating = now_rating - rating_thresholds[tier]
    return need_rating, current_tier_rating
