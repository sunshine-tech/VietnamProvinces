import pytest

from vietnam_provinces import Ward


@pytest.mark.parametrize(
    ('query', 'new_code', 'old_code'),
    [
        ('Xã Yên Viên', 541, 532),
        ('Xã La Phù', 9886, 9889),
        ('Xã Việt Lâm', 913, 967),
        ('Xã Hát Lót', 4105, 4135),
        ('Phường Sa Pả', 3006, 3002),
    ],
)
def test_legacy_ward_search_keeps_best_source_for_each_new_ward(query: str, new_code: int, old_code: int) -> None:
    results = Ward.search_from_legacy(name=query)
    assert [result.source_code for result in results if result.ward.code.value == new_code] == [old_code]
    assert [result.ward.code.value for result in Ward.search_from_legacy(code=old_code)].count(new_code) == 1
