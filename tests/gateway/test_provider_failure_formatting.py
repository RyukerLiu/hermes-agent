"""Regression tests for user-facing provider failure guidance."""

import gateway.run as gateway_run


def test_codex_quota_with_credentials_does_not_suggest_reauth(monkeypatch):
    monkeypatch.setattr(gateway_run, "_openai_codex_credentials_exist", lambda: True)

    message = gateway_run._format_provider_resolution_failure(
        RuntimeError(
            "No Codex credentials stored. Run hermes auth or hermes model. "
            "credential pool has no available entries: all exhausted after 429 usage limit"
        )
    )

    assert "Codex quota appears exhausted" in message
    assert "do not re-authenticate" in message
    assert "hermes auth" not in message
    assert "hermes model" not in message
    assert "No Codex credentials stored" not in message


def test_missing_codex_credentials_keeps_auth_failure(monkeypatch):
    monkeypatch.setattr(gateway_run, "_openai_codex_credentials_exist", lambda: False)

    message = gateway_run._format_provider_resolution_failure(
        RuntimeError("No Codex credentials stored. Run hermes auth to authenticate.")
    )

    assert "Provider authentication failed" in message
    assert "No Codex credentials stored" in message
    assert "hermes auth" in message
