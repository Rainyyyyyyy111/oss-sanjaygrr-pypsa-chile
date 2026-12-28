from pypsa_chile.parse import _BadValues, _to_float


def test_nan_cells_are_counted_and_read_as_zero():
    bad = _BadValues()
    assert _to_float(float("nan"), bad) == 0.0
    assert _to_float("NaN", bad) == 0.0
    assert bad.count == 2
    assert bad.examples == ["nan", "NaN"]
