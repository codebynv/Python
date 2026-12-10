import importlib.util
from pathlib import Path

import pytest


def load_module(name: str, relative_path: str):
    root = Path(__file__).resolve().parents[1]
    path = root / relative_path
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


bmi = load_module("bmi", "Programs/Unit-1/Syllabus/10_BMI_Calculator.py")
mm = load_module("minmax", "Home Work/List practice program/06_Max_Min_Without_Function.py")


def test_calculate_bmi_normal():
    assert bmi.calculate_bmi(70, 1.75) == 22.86


def test_calculate_bmi_rejects_invalid_height():
    with pytest.raises(ValueError):
        bmi.calculate_bmi(70, 0)


def test_bmi_category_boundaries():
    assert bmi.bmi_category(18.4) == "Underweight"
    assert bmi.bmi_category(18.5) == "Normal"
    assert bmi.bmi_category(25.0) == "Overweight"
    assert bmi.bmi_category(30.0) == "Obese"


def test_find_min_max():
    assert mm.find_min_max([45, 12, 78, 23, 9, 56]) == (9, 78)
    assert mm.find_min_max([-1, -5, -2]) == (-5, -1)


def test_find_min_max_empty():
    with pytest.raises(ValueError):
        mm.find_min_max([])
