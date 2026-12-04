"""The Philadelphia tax-year table: TY2015 bills at 1.34%, every year since TY2016 at a combined 1.3998%, and the
Homestead Exemption steps $30,000 -> $40,000 -> $45,000 -> $80,000 -> $100,000 at TY2019, TY2020, TY2023 and TY2025
(Phila. Code §§ 19-1301, 19-1801, 19-1301.1, the City's rate schedule, and the bills cited beside `_PARAMS`)."""
import pytest

from lvt.philadelphia import SUPPORTED_TAX_YEARS, tax_year_params

HOMESTEAD = {2015: 30_000, 2018: 30_000, 2019: 40_000, 2020: 45_000, 2021: 45_000, 2022: 45_000, 2023: 80_000, 2024: 80_000, 2025: 100_000, 2026: 100_000, 2027: 100_000}


def test_years_are_contiguous_from_2015():
    assert SUPPORTED_TAX_YEARS == tuple(range(2015, 2028))


def test_ty2015_is_the_pre_2016_rate():
    p = tax_year_params(2015)
    assert (p.city_rate_pct, p.school_rate_pct, p.combined_rate_pct) == (0.6018, 0.7382, 1.34)


@pytest.mark.parametrize("year", [y for y in SUPPORTED_TAX_YEARS if y >= 2016])
def test_combined_rate_is_unchanged_since_2016(year):
    assert tax_year_params(year).combined_rate_pct == pytest.approx(1.3998)


@pytest.mark.parametrize("year,amount", HOMESTEAD.items())
def test_homestead_steps(year, amount):
    assert tax_year_params(year).homestead_exemption == amount


def test_split_moved_in_2025():
    assert tax_year_params(2024).city_rate_pct == 0.6317
    assert tax_year_params(2025).city_rate_pct == 0.6159
    assert tax_year_params(2025).school_rate_pct == 0.7839


def test_unknown_year_names_the_fix():
    with pytest.raises(KeyError, match="cited rate"):
        tax_year_params(2014)
