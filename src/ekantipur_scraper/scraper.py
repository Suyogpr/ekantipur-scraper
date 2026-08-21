import json
from playwright.sync_api import sync_playwright

def get_entertainment_articles(page, limit = 5):
    """Extract the top 5 entertainment articles from ekantipur.com."""

    #Each individual card doesnt have a distinct category, checked the html
    #and confirmed no category exists so its read once and reused for every article.

    category_el = page.query_selector("div.category-name p a")
    category = category_el.text_content().strip() if category_el else None

    #Instead of searching the entire site,
    #limiting the search to the wrapper that holds the article list.

    wrapper = page.query_selector("div.category-wrapper")
    if wrapper is None:
        return []

    cards = wrapper.query_selector_all("div.category")[:limit]

    articles = []
    for card in cards:
        title_el = card.query_selector("h2 a")
        title = title_el.text_content().strip() if title_el else None

        #Some images are lazy-loaded, so the actual image url is stored in the "data-src"
        #attribute instead of "src"

        img_el = card.query_selector("div.category-image img")
        image_url = None
        if img_el:
            image_url = img_el.get_attribute("data-src") or img_el.get_attribute("src")

        #Author count varies for each card
        #some have none, some have 1, some have 2
        #so the authors are joined with a comma to form a single string.

        author_els = card.query_selector_all("div.author-name a")
        if author_els:
            names = [a.text_content().strip() for a in author_els]
            author = ", ".join(names)
            # print(repr(author))
        else:
            author = None

        articles.append({
            "title": title,
            "image_url": image_url,
            "category": category,
            "author": author,
        })

    return articles

def get_cartoon_of_the_day(page):
    """Extract the cartoon of the Day block from ekantipur.com."""

    wrapper = page.query_selector("div.cartoon-slider")
    if wrapper is None:
        return None

    #the "active" slide is the one that is currently visible, so we need to find that one

    active_slide = wrapper.query_selector("div.swiper-slide.swiper-slide-active")
    if active_slide is None:
        # fallback: if "active" class isnt present yet(swiper not fully initialized),
        # just take the the first slide in DOM order
        active_slide = wrapper.query_selector("div.swiper-slide.c-slide")

    if active_slide is None:
        return None

    #Same lazy load pattern as the article images: prefer data-src over src
    #as it may just be a placeholder until the browser scrolls to it.

    img_el = active_slide.query_selector("img")
    image_url = None
    if img_el:
        image_url = img_el.get_attribute("data-src") or img_el.get_attribute("src")
        title = img_el.get_attribute("alt")
    else:
        title = None

    #no author/credit is exposed anywhere near this widget on the homepage

    author = None

    return {
        "title": title,
        "image_url": image_url,
        "author": author,
    }

def main():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        # Task 1: Scrape entertainment articles
        page.goto("https://ekantipur.com/entertainment")
        page.wait_for_selector("div.category-wrapper")  # Wait for the category block to load
        articles = get_entertainment_articles(page, limit=5)

        # Task 2: Scrape cartoon of the day
        page.goto("https://ekantipur.com")
        page.wait_for_selector("div.cartoon-slider")  # Wait for the cartoon block to load
        cartoon = get_cartoon_of_the_day(page)

        browser.close()

    output = {
        "entertainment_news": articles,
        "cartoon_of_the_day": cartoon,
    }

    #ensure_ascii = False to preserve Devnagari characters in the output JSON,
    #and indent=2 for readability

    with open("output.json", "w", encoding="utf-8") as f:
        json.dump(output, f, ensure_ascii=False, indent=2)

    print("Saved output.json")

if __name__ == "__main__":
    main()