from ..core.dto import UserDTO
from ..infrastructure.db.dals import AuthDal, UserDal


class UserService:
    """Управление пользователями: регистрация и удаление аккаунта."""

    def __init__(self, auth_dal: AuthDal, user_dal: UserDal) -> None:
        self.auth_dal = auth_dal
        self.user_dal = user_dal

    async def register(self, username: str, bio: str | None, password: str) -> UserDTO:
        """Создаёт пользователя → возвращает UserDTO."""
        pass

    async def unregister(self, user: UserDTO) -> None:
        """Удаляет пользователя и все его сессии."""
        pass
