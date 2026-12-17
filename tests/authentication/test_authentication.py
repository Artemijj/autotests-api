from http import HTTPStatus

import pytest

from clients.authentication.authentication_client import AuthenticationClient
from clients.authentication.authentication_schema import LoginRequestSchema, LoginResponseSchema
from clients.users.public_users_client import PublicUsersClient
from fixtures.users import UserFixture  # Заменяем импорт
from tools.assertions.authentication import assert_login_response
from tools.assertions.base import assert_status_code
from tools.assertions.schema import validate_json_schema


@pytest.mark.regression
@pytest.mark.authentication
class TestAuthentication:


    def test_login(self, function_user: UserFixture,  # Используем фикстуру для создания пользователя
                   authentication_client: AuthenticationClient):
        # 1. Инициализируем клиентов
        # Перенесено в фикстуру

        # 2. Создаем нового пользователя
        # Перенесено в фикстуру

        # 3. Выполняем аутентификацию
        # Запрос на логин (login_request -> request)
        request = LoginRequestSchema(
            email=function_user.email,
            password=function_user.password
        )
        # Выполняем логин (login_response -> response)
        response = authentication_client.login_api(request)

        # 4. Десериализуем JSON-ответ в Pydantic-модель
        # Валидация ответа (login_response_data -> response_data)
        response_data = LoginResponseSchema.model_validate_json(response.text)

        # 5. Проверяем статус-код и тело ответа
        assert_status_code(response.status_code, HTTPStatus.OK)
        assert_login_response(response_data)

        # 6. Валидируем JSON-схему
        validate_json_schema(response.json(), response_data.model_json_schema())
