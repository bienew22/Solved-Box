from models import UserProfile


def add_space(prefix: str, length: int, suffix: object) -> str:
    prefix_length = len(prefix)
    suffix_length = len(str(suffix))
    return (
        prefix
        + " " * (length - prefix_length - suffix_length)
        + str(suffix)
    )


def make_graph(percent: float, size: int) -> str:
    full = int(size * (percent / 100))
    return "⬛" * full + "⬜" * (size - full)


def format_profile(user_data: UserProfile, user_name: str) -> str:
    gist_width = 23
    between_text = " " * 3
    rank_and_name = f"#{user_data.rank:,} @{user_name}"

    now_rating = user_data.now_rating
    need_rating = user_data.need_rating
    if need_rating == 0:
        now_rating, need_rating = 1, 1

    percent = now_rating / need_rating * 100
    display_percent = f"{round(percent, 1)}% ({user_data.rating:,})"
    graph = make_graph(percent, 15)
    special_space = "ㅤ"

    content = [
        add_space(user_data.tier, gist_width, special_space),
        between_text,
        add_space(special_space, gist_width, rank_and_name),
        "\n",
        add_space(graph, gist_width + gist_width // 2 - 4, display_percent),
        "\n",
        add_space("✅ Solved :", gist_width, user_data.solved),
        between_text,
        add_space("🔥 Streak : ", gist_width, user_data.streak),
        "\n",
        add_space("💠 Class  :", gist_width, user_data.classValue),
        between_text,
        add_space("🧭 Arena  :", gist_width, user_data.arena),
        "\n",
    ]
    return "".join(content)
