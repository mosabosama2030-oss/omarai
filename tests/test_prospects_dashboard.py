"""HTTP route regression tests for the live prospects dashboard."""
from __future__ import annotations

from urllib.request import urlopen


def test_prospects_dashboard_is_served_by_the_application(local_api):
    with urlopen(local_api + "/prospects", timeout=3) as response:
        body = response.read().decode("utf-8")
        assert response.status == 200
        assert response.headers.get_content_type() == "text/html"
        assert 'lang="ar" dir="rtl"' in body
        assert "fetch('/api/leads?limit=500')" in body
        assert "localStorage" not in body
        assert "sessionStorage" not in body
