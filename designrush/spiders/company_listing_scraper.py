import scrapy


class CompanyListingScraperSpider(scrapy.Spider):
    name = "company_listing_scraper"
    allowed_domains = ["www.designrush.com"]
    start_urls = ["https://www.designrush.com/agency/website-design-development?location=3499"]

    def parse(self, response):
        company_links = response.css('a.gtm-logo.gtm-agency-profile-link::attr(href)').getall()
        for link in company_links:
            yield response.follow(link, callback=self.parse_company)

        next_page = response.css('li.outer-item-next a::attr(href)').get()

        if next_page:
            yield response.follow(next_page, callback=self.parse)

    def parse_company(self, response):
        yield {
            'company_name': response.css('h1.title span::text').get(),
            'company_website': response.css('h1.title a::attr(href)').get(),
            'company_address': response.css('address.d-flex span::text').get(),
            'employee_size': response.xpath('//dt[contains(text(),"Number of Employees")]/following-sibling::dd[1]/text()').get(),
            'other_address': response.xpath('//div[text()="Other Locations"]/following-sibling::div[1]//address/text()').getall(),
        }

