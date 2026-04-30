"""Blackbox provider implementation."""

from __future__ import annotations

from providers.anthropic_messages import AnthropicMessagesTransport
from providers.base import ProviderConfig


class BlackboxProvider(AnthropicMessagesTransport):
    """Blackbox provider using Anthropic Messages API."""

    def __init__(self, config: ProviderConfig) -> None:
        super().__init__(
            config=config,
            provider_name="blackbox",
        )