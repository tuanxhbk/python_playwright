import pytest

@pytest.fixture(scope="session", autouse=True)
def base_url():
    return "https://opensource-demo.orangehrmlive.com/"