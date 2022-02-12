import pytest

from google.oauth2 import service_account


@pytest.fixture(scope="module", autouse=True)
def credentials_file(module_mocker):
    mock = module_mocker.patch.object(
        service_account.Credentials, "from_service_account_file"
    )
    mock.return_value = module_mocker.sentinel.credentials
    return mock
