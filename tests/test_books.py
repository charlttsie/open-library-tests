import pytest

# Book IDs for Wuthering Heights, Tales from Moomin Valley and Solaris.
valid_book_ids = ['OL21177W', 'OL21701279M', 'OL24830232M']

# OL21177W (Wuthering Heights) is used for single-book tests because 'description' is an optional field
# in the Open Library API and not all works have it populated.
book_with_description = 'OL21177W'


class TestBooksEndpoint:
    @pytest.mark.smoke
    @pytest.mark.parametrize('book_id', valid_book_ids)
    def test_get_valid_book_returns_200(self, base_url, http_session, book_id):
        response = http_session.get(f'{base_url}/works/{book_id}.json')
        assert response.status_code == 200

    @pytest.mark.smoke
    def test_get_invalid_book_returns_404(self, base_url, http_session):
        invalid_book_id = 'OL00000000W'
        response = http_session.get(f'{base_url}/works/{invalid_book_id}.json')
        assert response.status_code == 404

    @pytest.mark.smoke
    def test_book_response_is_json(self, base_url, http_session):
        response = http_session.get(f'{base_url}/works/{book_with_description}.json')
        assert response.headers['Content-Type'].startswith('application/json'), (
            f"Expected JSON content type, got {response.headers['Content-Type']!r}"
        )

    @pytest.mark.schema
    @pytest.mark.parametrize('book_id', valid_book_ids)
    def test_book_title_is_non_empty_string(self, base_url, http_session, book_id):
        response = http_session.get(f'{base_url}/works/{book_id}.json')
        data = response.json()
        assert isinstance(data['title'], str), (
            f"Expected 'title' to be str, got {type(data['title']).__name__}"
        )
        assert len(data['title']) > 0, (
            f"Expected non-empty 'title' for book {book_id}"
        )

    @pytest.mark.schema
    def test_book_has_description(self, base_url, http_session):
        response = http_session.get(f'{base_url}/works/{book_with_description}.json')
        data = response.json()
        assert 'description' in data, (
            f"Expected 'description' field in response for book {book_with_description}"
        )
