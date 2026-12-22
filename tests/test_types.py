import tomlkit

from tomlkit.items import Array
from tomlkit.items import Table


def test_custom_list_add_returns_combined_items() -> None:
    arr = tomlkit.array()
    arr.extend([1, 2, 3])

    result = arr + [4, 5]  # noqa: RUF005 (exercising __add__ itself)

    assert result == [1, 2, 3, 4, 5]


def test_custom_list_iadd_mutates_in_place_and_keeps_wrapper_type() -> None:
    arr = tomlkit.array()
    arr.extend([1, 2])
    original_id = id(arr)

    arr += [9]

    assert arr == [1, 2, 9]
    assert isinstance(arr, Array)
    assert id(arr) == original_id


