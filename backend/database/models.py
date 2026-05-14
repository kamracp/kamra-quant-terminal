from sqlalchemy import (
    Column,
    Integer,
    String,
    Float
)

from backend.database.db import Base


class Holding(Base):

    __tablename__ = "holdings"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    symbol = Column(String)

    quantity = Column(Integer)

    buy_price = Column(Float)


class Transaction(Base):

    __tablename__ = "transactions"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    symbol = Column(String)

    action = Column(String)

    quantity = Column(Integer)

    price = Column(Float)


class Subscriber(Base):

    __tablename__ = "subscribers"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    name = Column(String)

    email = Column(String)

    whatsapp = Column(String)


class Order(Base):

    __tablename__ = "orders"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    symbol = Column(String)

    side = Column(String)

    quantity = Column(Integer)

    price = Column(Float)

    status = Column(String)


class Watchlist(Base):

    __tablename__ = "watchlist"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    symbol = Column(String)