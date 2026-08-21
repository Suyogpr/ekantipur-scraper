## 1. Selectors and Extraction Approach

### Entertainment articles

- Article cards are located inside `div.category-wrapper`, with each card using `div.category`.
- Title: `h2 a` inside the article card.
- Image: `div.category-image img`.
- Image URL: check `data-src` first for lazy-loaded images, then fall back to `src`.
- Author: `div.author-name a`.
- Author count varies between cards, so multiple author names are joined with `, `.
- The category label is displayed once in the page header at `div.category-name > p > a` and is reused for the five article records.

### Cartoon of the Day

- The Cartoon of the Day is displayed on the Ekantipur homepage inside `div.cartoon-slider`.
- The section is a Swiper carousel; the slide with `swiper-slide-active` is treated as the currently displayed cartoon.
- Title: the `alt` attribute of the cartoon image.
- Image URL: check `data-src` first, then fall back to `src`.
- No author/credit was exposed near the homepage cartoon, so `author` is returned as `null`.

I initially investigated `div.cartoon-wrapper` on the dedicated cartoon page, but found that the cartoon displayed there did not match the Cartoon of the Day shown on the homepage. I therefore switched the scraper to the homepage and validated the result against the live page.

## 2. What I Asked The AI

### Prompt 1: Cartoon of the Day

I asked the AI to create a synchronous Playwright function to extract the Cartoon of the Day from the Ekantipur homepage.

Key requirements:
- Find the active slide inside the cartoon slider.
- Extract the image URL, checking `data-src` first and falling back to `src`.
- Extract the title from the image `alt` attribute.
- Return `title`, `image_url`, and `author`.
- Do not hardcode extracted values.
- Show the function before writing it to the file.

### Prompt 2: Entertainment articles

I asked the AI to create a synchronous Playwright function to extract the top five entertainment article cards.

Key requirements:
- Extract `title`, `image_url`, `category`, and `author`.
- Return `None` when an article has no author.
- Support multiple authors by joining their names with `, `.
- Return a list of dictionaries with the required fields.
- Show the function before writing it to the file.

## 3. Issue Found During Validation

An earlier AI-generated version of the cartoon function assumed that the text would always use the format `title - author`. The live page instead contained a trailing dash without the expected spacing. Because the code split specifically on ` - `, it failed to remove the trailing dash and silently produced an incorrect title.

I detected the issue by printing the raw result and comparing it with the live page. The earlier implementation was corrected to handle the dash more robustly and check that the expected parts existed before accessing them.

Separately, I initially investigated the dedicated cartoon page using `div.cartoon-wrapper`. Although the scraper extracted the requested fields correctly there, the displayed cartoon did not match the Cartoon of the Day shown on the homepage. This was not an AI implementation error because the AI had followed the original prompt. I identified the issue through manual comparison with the live homepage and changed the scraper to use the homepage cartoon slider instead.
