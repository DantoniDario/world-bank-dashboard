from src import extract


def test_fetch_all_pages():

    # Simulate two API pages
    responses = [
        [
            {"pages": 2},
            [{"id": "CHE"}, {"id": "FRA"}]
        ],
        [
            {"pages": 2},
            [{"id": "USA"}]
        ]
    ]

    class MockResponse:

        def __init__(self, data):
            self.data = data

        def raise_for_status(self):
            pass

        def json(self):
            return self.data

    response_queue = iter(responses)

    def mock_get(*args, **kwargs):
        return MockResponse(next(response_queue))

    extract.session.get = mock_get

    result = extract.fetch_all_pages(
        "https://example.com",
        {}
    )

    assert len(result) == 3
    assert [item["id"] for item in result] == ["CHE", "FRA", "USA"]


def test_get_country_codes(monkeypatch):

    economies = [
        {"id": "CHE", "region": {"id": "ECS"}},
        {"id": "USA", "region": {"id": "NAC"}},
        {"id": "WLD", "region": {"id": "NA"}},
        {"id": "FRA", "region": {"id": "ECS"}},
        {"region": {"id": "ECS"}}
    ]

    monkeypatch.setattr(
        extract,
        "fetch_all_pages",
        lambda url, params: economies
    )

    result = extract.get_country_codes()

    assert result == ["CHE", "FRA", "USA"]
    assert "WLD" not in result


def test_extract_indicator_batches_countries(monkeypatch):

    # 21 economies should produce two batches:
    # one with 20 economies and one with 1
    country_codes = [f"C{i:02d}" for i in range(21)]

    calls = []

    def mock_fetch_all_pages(url, params):

        calls.append((url, params))

        return [{"value": len(calls)}]

    monkeypatch.setattr(
        extract,
        "fetch_all_pages",
        mock_fetch_all_pages
    )

    result = extract.extract_indicator(
        "NY.GDP.MKTP.CD",
        country_codes
    )

    assert len(calls) == 2
    assert len(result) == 2

    assert "C00;C01" in calls[0][0]
    assert "C20/indicator/" in calls[1][0]

    assert calls[0][1]["date"] == "2000:2025"
