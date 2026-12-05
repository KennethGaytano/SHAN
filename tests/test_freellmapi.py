"""Tests for FreeLLMAPI provider.

Run with: pytest tests/test_freellmapi.py -v
"""

import os
import pytest
from unittest.mock import Mock, patch

# Add backend to path
import sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'backend'))

from ai_providers.freellmapi import FreeLLMAPIProvider


class TestFreeLLMAPIProvider:
    """Tests for FreeLLMAPIProvider class."""

    def test_init_requires_api_key(self):
        """Provider should require an API key."""
        with pytest.raises(ValueError, match="API key is required"):
            FreeLLMAPIProvider(api_key="")

    def test_init_with_valid_params(self):
        """Provider should initialize with valid parameters."""
        provider = FreeLLMAPIProvider(
            api_key="sk_test_key",
            base_url="https://api.freellmapi.ai/v1",
            timeout=60,
            max_retries=3
        )
        assert provider.api_key == "sk_test_key"
        assert provider.base_url == "https://api.freellmapi.ai/v1"
        assert provider.timeout == 60
        assert provider.max_retries == 3

    @patch('ai_providers.freellmapi.OpenAI')
    def test_chat_returns_content(self, mock_openai):
        """Chat method should return content string."""
        # Mock the OpenAI client
        mock_client = Mock()
        mock_response = Mock()
        mock_response.choices = [Mock()]
        mock_response.choices[0].message.content = "Hello, world!"
        mock_client.chat.completions.create.return_value = mock_response
        mock_openai.return_value = mock_client

        provider = FreeLLMAPIProvider(api_key="sk_test_key")
        result = provider.chat(
            messages=[{"role": "user", "content": "Hi"}],
            use_model="smart"
        )

        assert result == "Hello, world!"
        mock_client.chat.completions.create.assert_called_once()

    def test_model_constants(self):
        """Provider should have correct model constants."""
        assert FreeLLMAPIProvider.MODEL_RELIABLE == "auto:reliable"
        assert FreeLLMAPIProvider.MODEL_SMART == "auto:smart"
        assert FreeLLMAPIProvider.MODEL_FAST == "auto:fast"

    @patch('ai_providers.freellmapi.OpenAI')
    def test_test_connection_success(self, mock_openai):
        """test_connection should return True on success."""
        mock_client = Mock()
        mock_response = Mock()
        mock_response.choices = [Mock()]
        mock_response.choices[0].message.content = "test"
        mock_client.chat.completions.create.return_value = mock_response
        mock_openai.return_value = mock_client

        provider = FreeLLMAPIProvider(api_key="sk_test_key")
        result = provider.test_connection()

        assert result is True

    @patch('ai_providers.freellmapi.OpenAI')
    def test_test_connection_failure(self, mock_openai):
        """test_connection should return False on failure."""
        mock_openai.side_effect = Exception("Connection failed")

        provider = FreeLLMAPIProvider(api_key="sk_test_key")
        result = provider.test_connection()

        assert result is False

    @patch('ai_providers.freellmapi.OpenAI')
    def test_list_models(self, mock_openai):
        """list_models should return list of models."""
        mock_client = Mock()
        mock_data = [Mock(id="auto"), Mock(id="auto:smart"), Mock(id="gpt-4o")]
        mock_client.models.list.return_value = Mock(data=mock_data)
        mock_openai.return_value = mock_client

        provider = FreeLLMAPIProvider(api_key="sk_test_key")
        models = provider.list_models()

        assert "auto" in models
        assert "auto:smart" in models
        assert "gpt-4o" in models


class TestFreeLLMAPIProviderFromEnv:
    """Tests for environment variable initialization."""

    def test_from_env_missing_key(self):
        """from_env should raise error without API key."""
        with patch.dict(os.environ, {}, clear=True):
            with pytest.raises(ValueError, match="API key is required"):
                FreeLLMAPIProvider.from_env()

    @patch.dict(os.environ, {
        "FREELLMAPI_API_KEY": "sk_test_123",
        "FREELLMAPI_BASE_URL": "https://custom.api.com/v1",
        "AI_REQUEST_TIMEOUT": "30",
        "AI_MAX_RETRIES": "5"
    })
    @patch('ai_providers.freellmapi.OpenAI')
    def test_from_env_with_values(self, mock_openai):
        """from_env should use environment variables."""
        provider = FreeLLMAPIProvider.from_env()

        assert provider.api_key == "sk_test_123"
        assert provider.base_url == "https://custom.api.com/v1"
        assert provider.timeout == 30
        assert provider.max_retries == 5


if __name__ == "__main__":
    pytest.main([__file__, "-v"])