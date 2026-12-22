from __future__ import annotations

from typing import Any

import pytest

import tomlkit

from tomlkit.items import Null


@pytest.mark.parametrize(
    "source",
    ["[]", "[ ]", "[\n]", "[# note\n]", "[1]", "[1,2,]", "[1, # note\n2]"],
)
def test_appends_keep_values_formatting_and_indexes_in_sync(source: str) -> None:
    array = tomlkit.parse("x=" + source)["x"]
    expected = list(array)
    array.extend(value for value in ["new", 4, True])
    expected.extend(["new", 4, True])

    assert array == expected
    assert tomlkit.parse("x=" + array.as_string())["x"] == expected
    array[-1] = "changed"
    expected[-1] = "changed"
    assert tomlkit.parse("x=" + array.as_string())["x"] == expected
    assert array.pop() == expected.pop()
    array.insert(0, "first")
    expected.insert(0, "first")
    assert tomlkit.parse("x=" + array.as_string())["x"] == expected


def test_extend_self_and_append_after_deletion() -> None:
    array = tomlkit.item([1, 2])
    array.extend(array)
    assert array.as_string() == "[1, 2, 1, 2]"
    del array[1:3]
    array.append(3)
    assert array == [1, 2, 3]
    assert array.as_string() == "[1, 2, 3]"
