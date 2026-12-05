"""Settings for the loan rules, read from the environment in one place."""

import os
from dataclasses import dataclass


class ConfigError(Exception):
    """A setting is present but cannot be used."""


@dataclass
class Settings:
    bank_name: str
    min_credit_score: int
    max_foir: float


def load_settings(env=None) -> Settings:
    """Read settings from env (a dict). With no argument, use os.environ.

    Missing settings fall back to defaults. A setting that is present but
    not a number raises ConfigError, so the program stops at start-up
    instead of failing later in the middle of a customer's request.
    """
    pass   # YOU: replace this line
