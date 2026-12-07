from src.app.repositories.user_repository import UserRepository
from src.app.schemas.user import UserResponse


class UserService:
    def __init__(self, repository: UserRepository) -> None:
        self.repository = repository

    def get_user(self, user_id: int) -> UserResponse | None:
        user = self.repository.get_by_id(user_id)
        if user is None:
            return None
        return UserResponse.model_validate(user)
