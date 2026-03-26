import time
import pytest

search_queries = ['i, robot', 'tove jansson', 'non-fiction']
author_queries = ['orwell', 'sapolsky', 'sapkowski']

def _search(http_session, base_url, **params):
    return http_session.get(f'{base_url}/search.json', params=params)


class TestSearchEndpoint:
    @pytest.mark.smoke
    def test_search_response_is_json(self, base_url, http_session):
        response = _search(http_session, base_url, q='hobbit')
        assert response.headers['Content-Type'].startswith('application/json'), (
            f"Expected JSON content type, got {response.headers['Content-Type']!r}"
        )

    @pytest.mark.smoke
    @pytest.mark.parametrize('query', search_queries)
    def test_search_returns_200(self, base_url, http_session, query):
        response = _search(http_session, base_url, q=query)
        assert response.status_code == 200

    @pytest.mark.smoke
    @pytest.mark.parametrize('query', search_queries)
    def test_search_returns_results(self, base_url, http_session, query):
        response = _search(http_session, base_url, q=query)
        data = response.json()
        assert len(data['docs']) > 0, (
            f"Expected results for query {query!r}, got none"
        )

    @pytest.mark.smoke
    @pytest.mark.parametrize('author', author_queries)
    def test_search_by_author_returns_results(self, base_url, http_session, author):
        response = _search(http_session, base_url, q=author)
        data = response.json()
        assert data['numFound'] > 0, (
            f"Expected results for author {author!r}, got none"
        )

    @pytest.mark.smoke
    def test_empty_search_returns_response(self, base_url, http_session):
        response = _search(http_session, base_url, q='')
        assert response.status_code == 200

    @pytest.mark.schema
    def test_search_result_schema(self, base_url, http_session):
        response = _search(http_session, base_url, q='hobbit')
        data = response.json()
        first = data['docs'][0]
        assert isinstance(first['title'], str), (
            f"Expected 'title' to be str, got {type(first['title']).__name__}"
        )
        # 'author_name' and 'first_publish_year' are optional, so we need to assert they're present first.
        assert 'author_name' in first, "Expected 'author_name' field in search result"
        assert isinstance(first['author_name'], list), (
            f"Expected 'author_name' to be list, got {type(first['author_name']).__name__}"
        )
        assert 'first_publish_year' in first, "Expected 'first_publish_year' field in search result"
        assert isinstance(first['first_publish_year'], int), (
            f"Expected 'first_publish_year' to be int, got {type(first['first_publish_year']).__name__}"
        )

    @pytest.mark.slow
    def test_search_response_time(self, base_url, http_session):
        start = time.perf_counter()
        _search(http_session, base_url, q='the three-body problem')
        duration = time.perf_counter() - start
        assert duration < 5, f'Response took too long: {duration:.2f}s'
