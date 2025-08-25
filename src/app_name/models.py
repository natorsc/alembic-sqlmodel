from datetime import datetime, timezone
from typing import List, Optional

from sqlmodel import Field, Relationship, SQLModel, func


class Base(SQLModel):
    created_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc),
    )
    updated_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc),
        sa_column_kwargs={'onupdate': func.now()},
    )


class Address(Base, table=True):
    __tablename__ = 'address'

    id: Optional[int] = Field(primary_key=True)
    email_address: str = Field(index=True)
    user_id: int = Field(foreign_key='user_account.id')

    user: 'User' = Relationship(back_populates='addresses')

    def __repr__(self) -> str:
        return f'Address(id={self.id!r}, email_address={self.email_address!r})'


class User(Base, table=True):
    __tablename__ = 'user_account'

    id: Optional[int] = Field(primary_key=True)
    name: str = Field(max_length=30)
    fullname: Optional[str] = None
    addresses: List['Address'] = Relationship(
        back_populates='user',
        sa_relationship_kwargs={'cascade': 'all, delete-orphan'},
    )

    def __repr__(self) -> str:
        return f'User(id={self.id!r}, name={self.name!r}, \
            fullname={self.fullname!r})'
