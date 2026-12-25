from __future__ import annotations

import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1] / "web"


def inline_script() -> str:
    html = (ROOT / "prospects.html").read_text(encoding="utf-8")
    scripts = re.findall(r"<script[^>]*>([\s\S]*?)</script\s*>", html, re.IGNORECASE)
    assert scripts, "prospects.html must contain its application script"
    return "\n".join(scripts)


def function_source(script: str, name: str) -> str:
    match = re.search(
        rf"(?:async\s+)?function\s+{re.escape(name)}\s*\([^)]*\)\s*\{{",
        script,
    )
    assert match, f"function {name} must exist"
    next_function = re.search(
        r"\n(?:async\s+)?function\s+[A-Za-z_$]", script[match.end():]
    )
    end = match.end() + next_function.start() if next_function else len(script)
    return script[match.start():end]


def test_prospects_api_discards_responses_from_an_expired_session():
    body = function_source(inline_script(), "api")
    assert "const requestSessionVersion=state.sessionVersion" in body
    assert "state.sessionVersion!==requestSessionVersion" in body
    assert "clearProspectsSession({showLogin:true" in body


def test_session_invalidation_clears_tenant_scoped_ui_state_and_detail():
    body = function_source(inline_script(), "clearProspectsSession")
    for required in (
        "state.sessionVersion+=1",
        "state.role=''",
        "state.leads=[]",
        "state.filtered=[]",
        "state.active=null",
        "$('#detailBack').classList.remove('open')",
        "$('#detail').replaceChildren()",
        "$('#statusEditor').replaceChildren()",
        "render()",
        "if(showLogin)$('#auth').classList.add('open')",
    ):
        assert required in body


def test_prospects_load_does_not_apply_or_surface_a_stale_session_failure():
    body = function_source(inline_script(), "load")
    assert "const requestSessionVersion=state.sessionVersion,requestId=++state.loadSequence" in body
    guard = "if(state.sessionVersion!==requestSessionVersion||state.loadSequence!==requestId)return false"
    assert body.count(guard) == 2
    assert body.index(guard) < body.index("state.leads=Array.isArray")
    assert body.rindex(guard) < body.index("connection(false")


def test_prospects_session_reset_invalidates_in_flight_loads():
    state = inline_script().split("state={", 1)[1].split("};let toastTimer", 1)[0]
    reset = function_source(inline_script(), "clearProspectsSession")
    assert "loadSequence:0" in state
    assert "state.loadSequence+=1" in reset


def test_prospects_login_invalidates_pending_requests_before_authenticating():
    script = inline_script()
    handler = script.split("$('#login').addEventListener", 1)[1].split("$('#logout').addEventListener", 1)[0]
    assert "requestSessionVersion=clearProspectsSession({showLogin:true,message:''})" in handler
    assert "if(state.sessionVersion!==requestSessionVersion)return" in handler
    assert handler.index("clearProspectsSession()") < handler.index("await bootstrap()")


def test_prospects_dashboard_exposes_server_side_logout_and_clears_local_data():
    script = inline_script()
    logout = function_source(script, "logout")
    assert "api('/api/session/logout'" in logout
    assert "clearProspectsSession({showLogin:true" in logout
    assert "تعذر تأكيد إبطال الجلسة على الخادم" in script
    assert 'id="logout"' in (ROOT / "prospects.html").read_text(encoding="utf-8")


def test_prospects_dashboard_never_injects_lead_text_as_html_and_opens_links_safely():
    script = inline_script()
    assert "innerHTML" not in script
    assert "textContent" in script
    assert "['https:','http:'].includes(u.protocol)" in script
    assert "a.rel='noopener noreferrer'" in script
