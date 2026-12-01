import pytest

from calculator.factory import CalculationFactory
from calculator.inputs import read_csv_values


@pytest.mark.parametrize("ddof,expected", [(0, 14.142135624), (1, 15.811388301)])
def test_csv_and_manual_statistics_match(tmp_path, ddof, expected):
    csv = tmp_path / "observations.csv"
    csv.write_text("label,value\na,10\nb,20\n\nc,30\nd,40\ne,50\n", encoding="utf-8")
    file_values = read_csv_values(csv)
    manual_values = (10, 20, 30, 40, 50)

    for values in (file_values, manual_values):
        assert CalculationFactory.create("mean", *values).get_result() == 30
        assert CalculationFactory.create("stddev", *values, ddof=ddof).get_result() == pytest.approx(expected)
    assert CalculationFactory.create("stddev", *manual_values).get_result() == pytest.approx(15.811388301)


@pytest.mark.parametrize("name,values,options", [
    ("mean", (), {}),
    ("stddev", (7,), {}),
    ("stddev", (7,), {"ddof": 0}),
    ("stddev", (2, 4), {"ddof": 3}),
    ("stddev", (2, 4), {"ddof": 0.5}),
    ("stddev", (2, 4), {"ddof": "bad"}),
])
def test_invalid_statistic_request(name, values, options):
    with pytest.raises(ValueError):
        CalculationFactory.create(name, *values, **options)


@pytest.mark.parametrize("content,expected", [
    ("number\n5\n", "column named value"),
    ('value\n""\n4\n', "finite"),
    ("value\nword\n4\n", "finite"),
    ("value\ninf\n4\n", "finite"),
    ("value\n", "operand count"),
])
def test_invalid_csv_values(tmp_path, content, expected):
    csv = tmp_path / "observations.csv"
    csv.write_text(content, encoding="utf-8")
    with pytest.raises(ValueError, match=expected):
        CalculationFactory.create("mean", *read_csv_values(csv))
