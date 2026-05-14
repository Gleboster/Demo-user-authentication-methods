from uuid import UUID

from ..core.dto import SessionDTO, UserDTO
from ..infrastructure.db.dals import AuthDal, UserDal


class AuthService:
    """Логика аутентификации: управление сессиями и их валидация."""

    def __init__(self, auth_dal: AuthDal, user_dal: UserDal) -> None:
        self.auth_dal = auth_dal
        self.user_dal = user_dal

    async def login(self, username: str, password: str) -> SessionDTO:
        """Проверяет credentials, создаёт сессию → возвращает SessionDTO."""
        pass

    async def logout(self, token: UUID) -> None:
        """Удаляет сессию по токену."""
        pass

    async def authenticate_session(self, token: UUID) -> UserDTO:
        """Валидирует токен сессии → возвращает владельца как UserDTO."""
        pass
