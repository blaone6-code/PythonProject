import pytest

from pages.main_page import MainPage
from pages.search_results_page import SearchResultsPage, SortFilter
from utils.config_reader import ConfigReader

config = ConfigReader()
BASE_URL = config.get("environment.url")


@pytest.mark.parametrize(
    ("name", "n", "filter_type"),
    [
        ("city", 10, SortFilter.PRICE_ASC),
        ("city", 15, SortFilter.PRICE_DESC),
        ("habits", 10, SortFilter.PRICE_ASC),
        ("habits", 15, SortFilter.PRICE_DESC),
    ],
)
def test_article_price_sorting(page, name, n, filter_type):
    page.goto(BASE_URL)

    main_page = MainPage(page)
    main_page.search_article(name)

    results_page = SearchResultsPage(page)
    results_page.set_sort_filter(filter_type)

    prices = results_page.get_first_n_prices(n)

    assert prices, f"Не найдены цены по запросу '{name}'"

    expected = sorted(prices, reverse=(filter_type is SortFilter.PRICE_DESC))
    assert prices == expected, (
        f"Цены не отсортированы по {filter_type.value}:\n"
        f"ожидалось: {expected}\n"
        f"фактически: {prices}"
    )