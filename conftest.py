import pytest
import requests

@pytest.fixture(scope="session")
def base_url():
    return 'https://openlibrary.org'


@pytest.fixture(scope="session")
def http_session():
    # Reuse a single session across all tests to avoid redundant connection setups.
    with requests.Session() as session:
        yield session
