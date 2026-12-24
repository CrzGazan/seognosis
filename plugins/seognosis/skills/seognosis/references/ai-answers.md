# AI answers (GEO)

AI tools answer with pages that they can open, understand and trust. Most of that is good SEO. There is no secret file or trick.

## Check on each important page
1. **Answer first.** The page answers its main question in one to three sentences near the top. It makes sense when read alone, with names in place of "we" and "it".
2. **Facts that can be quoted.** Numbers with units, dates, places, names, steps, comparisons. "Fast and affordable" cannot be quoted. "Ready in 3 days, from 40 euros" can.
3. **Something of its own.** Own data, tests, photos, prices or experience. Text that any site could have gives an AI no reason to name this one.
4. **Who says it.** Author with a role, date of the last real update, sources with links.
5. **In the page text.** Key facts must be text, not only in an image, a video, a PDF or behind a click that loads later.

If a page has none of 1 to 4, give a Warning. If one is missing and it fits the page, give an Idea with the text.

## Check on the whole site
- **Who is this?** One clear sentence on the home and About pages: name, what it does, for whom, where. Name, address, year and numbers are the same on all pages, in schema and in llms.txt. A conflict on the site is a Problem. A conflict only in llms.txt is a Warning.
- **Definition and question pages.** Clear pages that explain one term or answer one question are often quoted. Suggest them only where the owner knows the topic.
- **Other sites.** AI tools also use what others write. You cannot measure this fully here. Suggest honest ways: real reviews, partners, local lists, press. Never bought or fake mentions.

## Schema (structured data)
Schema is code that states facts about the page. It can give richer results in search. Google says that it is not needed for its AI answers.

| Page | Type |
|---|---|
| Home | Organization, or the right LocalBusiness type, plus WebSite |
| Article | Article, NewsArticle or BlogPosting, with author and dates |
| Product | Product with Offer |
| Service | Service with the provider |
| Event, recipe, video, job | Event, Recipe, VideoObject, JobPosting |
| Any page below home | BreadcrumbList |
| Term | DefinedTerm |

- It must be valid JSON and match what people see on the page. Prices, ratings or reviews that are not on the page: Problem.
- Reviews that a business publishes about itself do not give stars in Google. Do not suggest them.
- Missing schema: Idea. Broken schema: Problem.
- When you write schema, use only facts from the page, and write `[ADD: ...]` for missing ones. Say that it must be tested at validator.schema.org and in Google's Rich Results Test.

## What not to suggest
- Cutting text into small pieces for AI. Google says that there is no need.
- A second version of the page for bots, or hidden text for AI tools
- FAQ blocks with questions that nobody asks

## Ask the AI tools
Give the owner 5 real questions that a customer would ask without the name of the business, such as "Where can I rent an e-bike in Larkfield?". They ask them in ChatGPT, Gemini, Copilot, Perplexity and Claude, and note if the site is named. Answers change, so one try proves nothing. Repeat monthly.
