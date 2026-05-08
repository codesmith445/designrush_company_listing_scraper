# 🕷️ DesignRush Company Scraper (Philippines Focus)

A Scrapy-based web scraper that extracts web design and web development agencies listed on DesignRush, specifically filtering companies with locations in the Philippines.

---

## 📌 Project Overview

This project scrapes company profiles from DesignRush agency listings and collects structured data such as:

- Company Name
- Website URL
- Address (including Philippines-based locations)
- Employee Size
- Other Listed Locations

The scraper automatically paginates through listing pages and follows each company profile to extract detailed information.

---

## 🎯 Target Data

Each scraped company returns the following fields:

```json
{
  "company_name": "Example Agency",
  "company_website": "https://example.com",
  "company_address": "Manila, Philippines",
  "employee_size": "50 - 100",
  "other_address": ["Cebu, Philippines", "Davao, Philippines"]
}