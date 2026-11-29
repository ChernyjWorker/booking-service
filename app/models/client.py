from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

from app.models.base import TimeStampedMixin, UUIDPrimaryKeyMixin


class Client(UUIDPrimaryKeyMixin, TimeStampedMixin):
    __tablename__ = "clients"

    telegram_id: Mapped[str] = mapped_column(String(20), unique=True)
    name: Mapped[str] = mapped_column(String(255))

    def __str__(self):
        return f"{self.telegram_id} - {self.name}"
