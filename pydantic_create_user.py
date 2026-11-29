"""Pydantic-модели для эндпоинта создания пользователя POST /api/v1/users."""

from pydantic import BaseModel, Field, EmailStr


class UserSchema(BaseModel):
    """Модель данных пользователя."""

    id: str
    email: EmailStr
    last_name: str = Field(alias="lastName", min_length=1)
    first_name: str = Field(alias="firstName", min_length=1)
    middle_name: str = Field(alias="middleName", min_length=1)


class CreateUserRequestSchema(BaseModel):
    """Модель запроса на создание пользователя."""

    email: EmailStr
    password: str = Field(min_length=8)
    last_name: str = Field(alias="lastName", min_length=1)
    first_name: str = Field(alias="firstName", min_length=1)
    middle_name: str = Field(alias="middleName", min_length=1)


class CreateUserResponseSchema(BaseModel):
    """Модель ответа с данными созданного пользователя."""

    user: UserSchema