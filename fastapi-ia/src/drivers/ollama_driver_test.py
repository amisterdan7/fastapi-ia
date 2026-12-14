from unittest.mock import Mock

import pytest

from drivers import ollama_driver


def test_send_prompt_returns_response_content_and_sends_payload(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    messages = [
        {"role": "user", "content": "Olá, Ollama!"},
    ]
    response = Mock()
    response.json.return_value = {"message": {"content": "Olá! Como posso ajudar?"}}
    post = Mock(return_value=response)
    monkeypatch.setattr(ollama_driver.requests, "post", post)

    answer = ollama_driver.send_prompt(messages)

    assert answer == "Olá! Como posso ajudar?"
    post.assert_called_once_with(
        ollama_driver.OLLAMA_URL,
        json={
            "model": ollama_driver.OLLAMA_MODEL,
            "messages": messages,
            "stream": False,
        },
        timeout=ollama_driver.REQUEST_TIMEOUT,
    )
    response.raise_for_status.assert_called_once_with()
    response.json.assert_called_once_with()
