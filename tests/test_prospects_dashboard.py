"""HTTP route regression tests for the live prospects dashboard."""
from __future__ import annotations

import threading
from collections import defaultdict, deque
from http.server import ThreadingHTTPServer
from urllib.request import urlopen

import pytest

from agents.omarai import LeadStore
from api.omarai import Handler


@pytest.fixture
def prospects_api(tmp_path, monkeypatch):
    monkeypatch.setenv("OMARAI_ALLOW_LOOPBACK_AUTH", "1")
    monkeypatch.delenv("OMARAI_PUBLIC_DEPLOYMENT", raising=False)
    previous_store = Handler.store
    previous_times = Handler._request_times
    previous_cleanup = Handler._rate_last_cleanup
    Handler.store = LeadStore(tmp_path / "prospects.sqlite3")
    Handler._request_times = defaultdict(deque)
    Handler._rate_last_cleanup = 0.0
    server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        yield f"http://127.0.0.1:{server.server_port}"
    finally:
        server.shutdown()
        server.server_close()
        thread.join(timeout=3)
        Handler.store = previous_store
        Handler._request_times = previous_times
        Handler._rate_last_cleanup = previous_cleanup


def test_prospects_dashboard_is_served_by_the_application(prospects_api):
    with urlopen(prospects_api + "/prospects", timeout=3) as response:
        body = response.read().decode("utf-8")
        assert response.status == 200
        assert response.headers.get_content_type() == "text/html"
        assert 'lang="ar" dir="rtl"' in body
        assert "'/api/leads?limit=500'" in body
        assert "localStorage" not in body
        assert "sessionStorage" not in body
        assert "fonts.googleapis.com" not in body
