# Ekantipur Scraper

A Python scraper built with Playwright to extract structured data from Ekantipur.

## What it extracts

### Entertainment articles
- Top 5 articles from the Entertainment section
- Article title
- Image URL
- Category
- Author(s)

### Cartoon of the Day
- Current active cartoon from the homepage
- Cartoon title
- Image URL
- Author (when available)

## Technical approach

- Uses Playwright with Chromium in headless mode.
- Restricts article extraction to the relevant `category-wrapper`.
- Handles lazy-loaded images by checking `data-src` first and falling back to `src`.
- Handles multiple authors by joining their names into a single string.
- Uses the active slide in the homepage cartoon carousel, with a fallback when the active class is not yet available.
- Writes the extracted data to `output.json`.

## Setup

Requires Python 3.12+ and `uv`.

Install dependencies:

    uv sync

Install the Playwright browser:

    uv run playwright install chromium

## Usage

Run the scraper with:

    uv run ekantipur-scraper

The extracted data is saved to `output.json`.
