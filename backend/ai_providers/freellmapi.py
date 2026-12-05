"""FreeLLMAPI provider implementation for SHAN.

FreeLLMAPI provides OpenAI-compatible access to multiple LLMs at no cost.
https://freellmapi.ai/docs
"""

import os
import time
from typing import Optional, Dict, Any, List
from openai import OpenAI
from openai.types.chat import ChatCompletion


class FreeLLMAPIProvider:
    """FreeLLMAPI client for chat completions with auto-routing models."""

    # Recommended models for different use cases
    MODEL_RELIABLE = "auto:reliable"  # Most reliable - favors success rate
    MODEL_SMART = "auto:smart"  # Smartest - favors intelligence
    MODEL_FAST = "auto:fast"  # Fastest - favors speed
    MODEL_BALANCED = "auto:balanced"  # Balanced metrics
    MODEL_DEFAULT = "auto"  # Router picks best

    def __init__(
        self,
        api_key: str,
        base_url: str = "https://api.freellmapi.ai/v1",
        timeout: int = 120,
        max_retries: int = 2
    ):
        """Initialize FreeLLMAPI client.

        Args:
            api_key: FreeLLMAPI API key (Bearer token)
            base_url: API base URL
            timeout: Request timeout in seconds
            max_retries: Maximum retry attempts for failed requests
        """
        if not api_key:
            raise ValueError("FreeLLMAPI API key is required")

        self.api_key = api_key
        self.base_url = base_url
        self.timeout = timeout
        self.max_retries = max_retries

        self.client = OpenAI(
            api_key=api_key,
            base_url=base_url,
            timeout=timeout
        )

    @classmethod
    def from_env(cls) -> "FreeLLMAPIProvider":
        """Create provider from environment variables.

        Required env vars:
            - FREELLMAPI_API_KEY
            - FREELLMAPI_BASE_URL (optional, defaults to https://api.freellmapi.ai/v1)

        Optional:
            - AI_REQUEST_TIMEOUT
            - AI_MAX_RETRIES
        """
        api_key = os.getenv("FREELLMAPI_API_KEY")
        base_url = os.getenv("FREELLMAPI_BASE_URL", "https://api.freellmapi.ai/v1")
        timeout = int(os.getenv("AI_REQUEST_TIMEOUT", "120"))
        max_retries = int(os.getenv("AI_MAX_RETRIES", "2"))

        return cls(
            api_key=api_key,
            base_url=base_url,
            timeout=timeout,
            max_retries=max_retries
        )

    def chat_completion(
        self,
        model: str,
        messages: List[Dict[str, str]],
        **kwargs
    ) -> ChatCompletion:
        """Create a chat completion.

        Args:
            model: Model to use (e.g., 'auto:smart', 'auto:fast', 'auto:reliable')
            messages: List of message dicts with 'role' and 'content' keys
            **kwargs: Additional parameters passed to OpenAI API

        Returns:
            ChatCompletion object

        Raises:
            Exception: If API request fails after retries
        """
        last_error = None

        for attempt in range(self.max_retries + 1):
            try:
                return self.client.chat.completions.create(
                    model=model,
                    messages=messages,
                    **kwargs
                )
            except Exception as e:
                last_error = e
                if attempt < self.max_retries:
                    time.sleep(1 * (attempt + 1))  # Exponential backoff

        raise last_error

    def chat(
        self,
        messages: List[Dict[str, str]],
        use_model: str = "balanced",
        **kwargs
    ) -> str:
        """Create a chat completion and return the content.

        This is a convenience method for simple chat interactions.

        Args:
            messages: List of message dicts
            use_model: Which auto-routing model to use:
                - "reliable" -> auto:reliable
                - "smart" -> auto:smart
                - "fast" -> auto:fast
                - "balanced" -> auto:balanced
                - "default" -> auto
                - any other string -> used directly as model name
            **kwargs: Additional parameters passed to OpenAI API

        Returns:
            The assistant's response content as a string
        """
        model_map = {
            "reliable": self.MODEL_RELIABLE,
            "smart": self.MODEL_SMART,
            "fast": self.MODEL_FAST,
            "balanced": self.MODEL_BALANCED,
            "default": self.MODEL_DEFAULT,
        }
        model = model_map.get(use_model, use_model)

        response = self.chat_completion(model, messages, **kwargs)
        return response.choices[0].message.content

    def list_models(self) -> List[str]:
        """List available models.

        Returns:
            List of model IDs available through FreeLLMAPI
        """
        try:
            models = self.client.models.list()
            return [m.id for m in models.data]
        except Exception:
            # If listing fails, return known models
            return [
                "auto",
                "auto:reliable",
                "auto:smart",
                "auto:fast",
                "auto:cheap",
                "auto:balanced",
                "gemini-2.5-flash",
                "gemini-3.1-flash",
                "gpt-4o",
                "gpt-4.1",
                "Llama 4 Scout",
                "Llama 4 Maverick",
                "GLM-4.6V Flash",
                "Nemotron Nano 12B VL",
            ]

    def test_connection(self) -> bool:
        """Test the API connection.

        Returns:
            True if connection successful, False otherwise
        """
        try:
            # Test with a simple request
            self.chat_completion(
                model=self.MODEL_BALANCED,
                messages=[{"role": "user", "content": "Hello"}],
                max_tokens=1
            )
            return True
        except Exception:
            return False