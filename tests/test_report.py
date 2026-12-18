

import json
import pytest
from fieldcheck.cli import main
from fieldcheck.core import ndvi_value
import math

def test_valid_report(tmp_path):
    # temp folder
    output_file = tmp_path / "report.json"

    # start cli
    exit_code = main(["data/tiny.csv", "--output", str(output_file)])

    # testing
    assert exit_code == 0
    assert output_file.exists()

    data = json.loads(output_file.read_text(encoding="utf-8"))

    assert data["n_total"] == 8
    assert data["n_valid"] == 4
    assert data["mean_ndvi"] == pytest.approx(0.25)
    
# just for fun:
    # using parametrize for task on day 1
    
@pytest.mark.parametrize(
    "red, nir, quality, expected",
    [
        (0.2, 0.6, 0, 0.5),
        (0.6, 0.2, 0, -0.5),
        (0.3, 0.3, 0, 0.0),
        (0.0, 0.8, 0, 1.0),
        (0.0, 0.0, 0, math.nan),       # division by 0
        (math.nan, 0.1, 0, math.nan),  # handling NaN inputs
        (0.2, 0.8, 1, math.nan),       # bad quality flag
        (1.2, 0.4, 0, math.nan),       # input > 1.0
    ],
)

def test_clear_obs(red, nir, quality, expected):
    actual = ndvi_value(red, nir, quality)
    if math.isnan(expected):
        assert math.isnan(actual)
    else:
        assert actual == pytest.approx(expected)


def test_rejected_input(tmp_path):
    bad_csv = tmp_path / "broken.csv"
    bad_csv.write_text("spalte1,spalte2\nGarbage\n", encoding="utf-8")

    output_file = tmp_path / "report.json"

    # check return for bad
    return_value = main([str(bad_csv), "--output", str(output_file)])
    assert return_value == 2
    assert not output_file.exists()
