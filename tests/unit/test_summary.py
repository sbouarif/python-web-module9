from types import SimpleNamespace

from app.operations.summary import calculation_summary


def test_summary_counts_operations():
    calculations = [
        SimpleNamespace(type="Add"),
        SimpleNamespace(type="Add"),
        SimpleNamespace(type="Divide"),
    ]
    assert calculation_summary(calculations) == {
        "total": 3,
        "operations": {"Add": 2, "Sub": 0, "Multiply": 0, "Divide": 1, "Power": 0},
    }


def test_summary_empty():
    assert calculation_summary([])["total"] == 0
