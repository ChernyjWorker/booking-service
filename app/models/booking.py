from uuid import UUID

from sqlalchemy import CheckConstraint, ForeignKey, Integer, String, Uuid
from sqlalchemy import Enum as SQLAlchemyEnum
from sqlalchemy.orm import Mapped, mapped_column

from app.models.base import TimeStampedMixin, UUIDPrimaryKeyMixin
from app.models.enums import BookingStatus


class Booking(UUIDPrimaryKeyMixin, TimeStampedMixin):
    __tablename__ = "bookings"

    __table_args__ = (
        CheckConstraint("price >= 0", name="ck_bookings_price"),
        CheckConstraint("duration_minutes > 0", name="ck_bookings_duration"),
        CheckConstraint("ends_at > starts_at", name="ck_bookings_time"),
    )

    client_id: Mapped[UUID] = mapped_column(ForeignKey("clients.id"))
    service_id: Mapped[UUID] = mapped_column(Uuid, nullable=False)
    service_name: Mapped[str] = mapped_column(String(255))
    price: Mapped[int] = mapped_column(Integer)
    duration_minutes: Mapped[int] = mapped_column(Integer)
    starts_at: Mapped[int] = mapped_column(Integer)
    ends_at: Mapped[int] = mapped_column(Integer)
    status: Mapped[BookingStatus] = mapped_column(
        SQLAlchemyEnum(
            BookingStatus,
            name="booking_status",
            values_callable=lambda statuses: [status.value for status in statuses],
        ),
        default=BookingStatus.CONFIRMED,
        nullable=False,
    )
