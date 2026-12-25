# What each engine needs

Rules were checked in December 2026. They change. If you can search the web, check a rule at its source before you base a Problem on it.

## Google
- Reads the page code first, then usually runs JavaScript later.
- Uses the phone version of the site.
- Googlebot reads the first 2 MB of a page's code, before compression. Other Google tools may read more, so a good result in a Google test does not prove that a heavy page is fine.
- AI Overviews and AI Mode use the normal Google index. The page must be indexed and allowed to show a snippet. `nosnippet` or `max-snippet:0` keeps text out of them.
- Does not use llms.txt, and asks for no special AI schema and no cutting of text into pieces.
- Ignores `priority` and `changefreq` in sitemaps. Uses `lastmod` if it is honest.
- Spam rules cover pages made at scale mainly to rank, no matter if a person or an AI wrote them. AI-written text is allowed if it is useful and correct.
- Source: https://developers.google.com/search/docs

## Bing (also Microsoft Copilot)
- Do not rely on it to run JavaScript. Text in the server code is safer.
- Supports IndexNow, which tells it about new and changed pages at once. Google does not use IndexNow.
- Source: https://www.bing.com/webmasters/help

## Yandex
- robots.txt must be under 500 KB and answer 200. If not, Yandex treats the site as fully open. A redirect to another robots.txt is followed.
- `Clean-param` in robots.txt tells it to ignore tracking parameters. It is only for Yandex.
- Supports IndexNow.
- Region matters. The owner sets it in Yandex Webmaster and Yandex Business.
- Check Yandex on every site. It matters most for readers of Russian. If the site does not serve them, give Yandex findings as an Idea.
- Source: https://yandex.com/support/webmaster/en/

## AI tools
- ChatGPT search uses OAI-SearchBot. GPTBot is for training. The two are set separately in robots.txt. Source: https://developers.openai.com/api/docs/bots
- Claude uses ClaudeBot for training, Claude-SearchBot for search and Claude-User when a person asks.
- Perplexity uses PerplexityBot for search and Perplexity-User when a person asks.
- Tests show that most AI bots do not run JavaScript.
- Nobody can promise a mention.

# "Check this yourself" list

Put the lines that fit at the end of the report.

- Google Search Console: is every sitemap sent and read? Are important pages indexed (URL Inspection)? Any manual action or security issue? Is the site included in Google's generative AI features?
- Bing Webmaster Tools: sitemap sent, no blocked pages, IndexNow active
- Yandex Webmaster: sitemap sent, region set, no site problems
- Google Business Profile, Bing Places, Yandex Business: the same name, address, phone and hours as on the site
- PageSpeed Insights: test the home page and one page of each type on mobile
- Firewall or CDN: Googlebot, Bingbot, YandexBot, OAI-SearchBot, Claude-SearchBot and PerplexityBot are allowed
- Links from other sites: this check does not measure them, and they still matter
