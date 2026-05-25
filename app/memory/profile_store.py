from dataclasses import dataclass, field


@dataclass
class UserProfile:
    user_id: str
    strengths: list[str] = field(default_factory=list)
    weaknesses: list[str] = field(default_factory=list)
    learner_progress: dict[str, float] = field(default_factory=dict)


class ProfileStore:
    def __init__(self) -> None:
        self._profiles: dict[str, UserProfile] = {}

    def get_or_create(self, user_id: str) -> UserProfile:
        if user_id not in self._profiles:
            self._profiles[user_id] = UserProfile(user_id=user_id)
        return self._profiles[user_id]


profile_store = ProfileStore()
