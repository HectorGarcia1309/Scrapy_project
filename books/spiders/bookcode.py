import scrapy

class BookcodeSpider(scrapy.Spider):
    name = "bookcode"
    allowed_domains = ["books.toscrape.com"]
    start_urls = ["https://books.toscrape.com"]

    def parse(self, response):
        books = response.css("article.product_pod")

        for book in books:
            title = book.css("h3 a::attr(title)").get()
            price = book.css(".price_color::text").get()
            availability = book.css(".availability::text").get()

            if availability:
                availability = availability.strip()

            yield {
                "title": title,
                "price": price,
                "availability": availability
            }
