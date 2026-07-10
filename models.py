from sqlalchemy import (
    Column,
    Integer,
    String,
    Text,
    ForeignKey,
    TIMESTAMP,
    Enum
)

from sqlalchemy.dialects.postgresql import ARRAY

from sqlalchemy.orm import (
    declarative_base,
    relationship
)

from sqlalchemy.sql import func


Base = declarative_base()


# ---------------------
# USER
# ---------------------
class User(Base):

    __tablename__ = "users"

    __table_args__ = {
        "schema": "tracker"
    }

    user_id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    username = Column(
        String(20),
        nullable=False
    )

    email = Column(
        String(50),
        unique=True,
        nullable=False
    )

    password_hash = Column(
        Text,
        nullable=False
    )

    notes = relationship(
        "Note",
        back_populates="user",
        cascade="all, delete"
    )


# ---------------------
# NOTE
# ---------------------
class Note(Base):

    __tablename__ = "notes"

    __table_args__ = {
        "schema": "tracker"
    }

    note_id = Column(
        Integer,
        primary_key=True
    )

    user_id = Column(
        Integer,
        ForeignKey(
            "tracker.users.user_id",
            ondelete="CASCADE"
        ),
        nullable=False
    )

    title = Column(
        String(50)
    )

    content = Column(
        Text
    )

    category = Column(
        Text
    )

    status = Column(
        Enum(
            "draft",
            "review",
            "completed",
            name="notestatus"
        )
    )

    tags = Column(
        ARRAY(Text)
    )

    created_at = Column(
        TIMESTAMP,
        server_default=func.now()
    )

    user = relationship(
        "User",
        back_populates="notes"
    )