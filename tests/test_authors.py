import pytest

# Author IDs for Stanisław Lem, Douglas Adams and Cixin Liu.
valid_author_ids = ['OL29655A', 'OL272947A', 'OL7044246A']

# OL29655A (Stanisław Lem) is used for single-author tests because 'birth_date' is an optional field
# in the Open Library API and not all authors have it populated.
author_with_birth_date = 'OL29655A'


class TestAuthorsEndpoint:
    @pytest.mark.smoke
    @pytest.mark.parametrize('author_id', valid_author_ids)
    def test_get_valid_author_returns_200(self, base_url, http_session, author_id):
        response = http_session.get(f'{base_url}/authors/{author_id}.json')
        assert response.status_code == 200

    @pytest.mark.smoke
    def test_get_invalid_author_returns_404(self, base_url, http_session):
        invalid_author_id = 'OL00000000A'
        response = http_session.get(f'{base_url}/authors/{invalid_author_id}.json')
        assert response.status_code == 404

    @pytest.mark.smoke
    def test_author_response_is_json(self, base_url, http_session):
        response = http_session.get(f'{base_url}/authors/{author_with_birth_date}.json')
        assert response.headers['Content-Type'].startswith('application/json'), (
            f"Expected JSON content type, got {response.headers['Content-Type']!r}"
        )

    @pytest.mark.schema
    @pytest.mark.parametrize('author_id', valid_author_ids)
    def test_author_name_is_non_empty_string(self, base_url, http_session, author_id):
        response = http_session.get(f'{base_url}/authors/{author_id}.json')
        data = response.json()
        assert isinstance(data['name'], str), (
            f"Expected 'name' to be str, got {type(data['name']).__name__}"
        )
        assert len(data['name']) > 0, (
            f"Expected non-empty 'name' for author {author_id}"
        )

    @pytest.mark.schema
    def test_author_has_birth_date(self, base_url, http_session):
        response = http_session.get(f'{base_url}/authors/{author_with_birth_date}.json')
        data = response.json()
        assert 'birth_date' in data, (
            f"Expected 'birth_date' field in response for author {author_with_birth_date}"
        )
