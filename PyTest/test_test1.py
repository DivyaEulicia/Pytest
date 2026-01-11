import pytest
import datetime

@pytest.fixture
def test_data1():
    return [1, 2, 3, 4, 5]

def test_add(test_data1):
    assert sum(test_data1) == 15

@pytest.mark.skip(reason="Not implemented")
def test_a(test_data1):
    assert sum(test_data1) == 15

#@pytest.mark.skipif(datetime.now().year < 2024, reason="After 2024")
#def test_b():
#    pass

@pytest.mark.parametrize("actual,expected", [
("hello", "HELLO"),
("World", "WORLD"),
("", ""),
])
def test_compare(actual, expected):
    print("success")
    assert actual.upper() == expected