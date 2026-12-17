import re
from enum import StrEnum

from playwright.sync_api import Page, expect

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
        prices = self.get_first_n_prices()
        previous = self.article_prices.all_inner_texts()
        descending = filter_type is SortFilter.PRICE_DESC
        self.sort_filter.select_option(value=filter_type)
        expect(self.sort_filter).to_have_value(filter_type)
        if prices != sorted(prices, reverse=descending):
            expect(self.article_prices).not_to_have_text(previous, use_inner_text=True)

    def get_first_n_prices(self, n: int | None = None) -> list[int]:
        self.article_prices.first.wait_for(state="visible")

        prices = []
        count = self.article_prices.count()
        if n is not None:
            count = min(n, count)

        for i in range(count):
            raw_price = self.article_prices.nth(i).get_attribute("data-price")
            if raw_price is not None:
                prices.append(int(raw_price))

        return prices
