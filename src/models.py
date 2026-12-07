from dataclasses import dataclass


@dataclass
class UserProfile:
    tier: str = ""
    rank: int = 0
    now_rating: int = 0
    need_rating: int = 0
    rating: int = 0
    solved: str = ""
    streak: str = ""
    classValue: str = ""
    arena: str = ""

    def print_self(self) -> None:
        print(f"Tier   : {self.tier}")
        print(f"Rank   : {self.rank}")
        print(f"Rating : {self.rating}")
        print(f"Need   : {self.need_rating}")
        print(f"Solved : {self.solved}")
        print(f"Streak : {self.streak}")
        print(f"Class  : {self.classValue}")
        print(f"Arena  : {self.arena}")
