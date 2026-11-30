import re
from decimal import Decimal
from enum import StrEnum

from playwright.sync_api import Page

from pages.base_page import BasePage


class SortFilter(StrEnum):
    PRICE_ASC = "price_asc"
    PRICE_DESC = "price_desc"


class SearchResultsPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.sort_filter = page.get_by_test_id("filter-sort")
        self.article_prices = page.get_by_test_id(re.compile(r"^search-result-price-"))

    def set_sort_filter(self, filter_type: SortFilter):
        self.sort_filter.select_option(value=filter_type.value)
        self.page.wait_for_load_state("networkidle")

    def get_first_n_prices(self, n: int) -> list[Decimal]:
        self.article_prices.first.wait_for(state="visible")

        prices = []
        count = min(n, self.article_prices.count())

        for i in range(count):
            raw_price = self.article_prices.nth(i).get_attribute("data-price")
            if raw_price is not None:
                prices.append(Decimal(raw_price) / Decimal("100"))

        return prices