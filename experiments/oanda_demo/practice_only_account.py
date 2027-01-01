"""Practice-only account resolution for a scoped demo exception.

This module never constructs a Live URL and does not execute at import.
"""
from __future__ import annotations

from .lab import LabError, PRACTICE_ORIGIN
from .token_probe import _normalized_token, _resolve_from_authorized, authorized_account_ids

def resolve_practice_only(token: object, account_id: object, *, opener=None) -> str:
    """Validate authorized Practice account, fail closed on all Practice errors."""
    token, _ = _normalized_token(token)
    accounts = authorized_account_ids(token, opener=opener, origin=PRACTICE_ORIGIN)
    resolved, _, _ = _resolve_from_authorized(accounts, account_id)
    return resolved
