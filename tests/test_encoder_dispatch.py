from __future__ import annotations

import functools

from collections.abc import Iterator
from typing import Any

import pytest

from tomlkit import api
from tomlkit.exceptions import ConvertError
from tomlkit.items import CUSTOM_ENCODERS
from tomlkit.items import Item


@pytest.fixture(autouse=True)
def restore_encoders() -> Iterator[None]:
    original = CUSTOM_ENCODERS[:]
    CUSTOM_ENCODERS.clear()
    yield
    CUSTOM_ENCODERS[:] = original


