"""Тесты к bugs_08.py. Запуск: python -m pytest tests_bugs_08.py -v

Каждый тест должен падать на исходной версии функции и проходить после исправления.
"""

from bugs_08 import count_cheap_pairs, dedup_keep_two, is_mirror


def test_count_cheap_pairs_boundary():
    assert count_cheap_pairs([1, 2, 3], 3) == 0


def test_dedup_keep_two_boundary():
    ids = []
    assert dedup_keep_two(ids) == 0
    assert ids == []


def test_is_mirror_boundary():
    assert is_mirror(["a", "b"]) is False