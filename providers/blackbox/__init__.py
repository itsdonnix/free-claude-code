"""Blackbox provider - Anthropic-compatible native transport."""

from providers.defaults import BLACKBOX_DEFAULT_BASE

from .client import BlackboxProvider

__all__ = ["BLACKBOX_DEFAULT_BASE", "BlackboxProvider"]