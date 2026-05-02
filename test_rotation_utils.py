import pytest
from rotation_utils import adjust_rotation


def test_rotation_100():
    assert adjust_rotation(100) == 100

def test_rotation_460():
    assert adjust_rotation(460) == 100

def test_rotation_820():
    assert adjust_rotation(820) == 100

def test_rotation_negative_100():
    assert adjust_rotation(-100) == 260

def test_rotation_negative_460():
    assert adjust_rotation(-460) == 260

def test_rotation_negative_820():
    assert adjust_rotation(-820) == 260

def test_rotation_not_numeric():
    with pytest.raises(TypeError):
        adjust_rotation("abc")