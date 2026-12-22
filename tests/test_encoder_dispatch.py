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


def test_bound_method_with_context_subset() -> None:
    class Encoder:
        def __init__(self) -> None:
            self.captured: bool | None = None

        def encode(self, value: Any, *, _sort_keys: bool = False) -> Item:
            self.captured = _sort_keys
            return api.string("converted")

    encoder = Encoder()
    api.register_encoder(encoder.encode)
    assert api.item(object(), _sort_keys=True).as_string() == '"converted"'
    assert encoder.captured is True


def test_internal_typeerror_propagates_once() -> None:
    calls: list[Any] = []
    error = TypeError("encoder sentinel")

    def encode(value: Any, *, _parent: Item | None = None) -> Item:
        calls.append(value)
        raise error

    api.register_encoder(encode)
    with pytest.raises(TypeError) as caught:
        api.item(object())
    assert caught.value is error
    assert len(calls) == 1


def test_invalid_encoder_return_is_not_accepted() -> None:
    def invalid(value: Any) -> Any:
        return None

    api.register_encoder(invalid)
    with pytest.raises(ConvertError, match="expected to return"):
        api.item(object())


