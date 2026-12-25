# Can search engines and AI bots get in?

## robots.txt
Open `/robots.txt` on the main address.

| Check | Label if it fails |
|---|---|
| It answers 200 with plain text. A missing file (404) is allowed and means that everything is open | Problem if it answers 5xx or shows an HTML page |
| No `Disallow: /` under `User-agent: *` | Problem, unless the site should stay private |
| No important page or folder is closed. Compare every rule with the page list | Problem |
| CSS, JavaScript and image folders are open | Problem if pages need them to show content |
| It has a `Sitemap:` line with a full address on the right domain | Problem if wrong, Idea if missing |
| It is under 500 KB | Problem |

**How rules work.** A bot uses only the most specific group that names it. If there is a group for `Bingbot`, Bingbot ignores everything under `*`. So a small group for one bot can open folders that the owner wanted closed. The longest matching rule wins. If Allow and Disallow are equally long, Allow wins.

A page closed in robots.txt can still show up in search without a description. To keep a page out of search, use noindex and leave the page open in robots.txt. If a page is closed in robots.txt, bots never see its noindex.

## Bots, one by one
Check the rules for each and put the result in a table.

| Bot | What it is for | If it is blocked |
|---|---|---|
| Googlebot | Google Search, also its AI answers | Problem |
| Bingbot | Bing and Microsoft Copilot | Problem |
| YandexBot (rules may say `Yandex`) | Yandex | Problem if the owner wants Yandex |
| OAI-SearchBot | ChatGPT search | Problem |
| Claude-SearchBot | Search in Claude | Problem |
| PerplexityBot | Perplexity search | Problem |
| Applebot | Siri and Spotlight | Warning |
| ChatGPT-User, Claude-User, Perplexity-User | Open a page because a person asked. Some may ignore robots.txt | Warning |
| GPTBot, ClaudeBot, Google-Extended, Applebot-Extended, CCBot | AI training and similar uses. Google-Extended is a setting, not a separate bot. It does not affect Google Search | A choice of the owner. Explain it. Not a Problem |

If a search bot is blocked and it is clear that the owner did it on purpose (a comment in the file, or they said so), use Warning and explain the cost.

Bots that bring nothing and load the server (some SEO tool bots and scrapers) can be blocked. Give this as an Idea. Bad bots ignore robots.txt, so real blocking is done in the firewall.

**Firewalls.** You cannot see from outside if a firewall blocks real bots. If you meet a human check or a 403, give a Warning: check the bot settings in the firewall or CDN, and test with the URL Inspection tool in Google Search Console.

## noindex and closed pages
- Look for `noindex` in the robots meta tag and in the `X-Robots-Tag` header. The header works for all files and is easy to miss.
- noindex on a page that should be found: Problem.
- noindex on thank-you pages, search results, carts, tags and filters: usually right.
- Thin or private pages that are open: Idea to use noindex.

## Sitemap
Find it in robots.txt, then try `/sitemap.xml`, `/sitemap_index.xml` and `/wp-sitemap.xml`. Open the child sitemaps too.

- It must be XML that opens, on the right domain, with full addresses.
- It must hold only pages that answer 200, are not redirected, are not noindex and are their own canonical. Anything else is a Problem.
- Compare it with the menu and the links. Important pages that are missing: Problem.
- `lastmod` should be the real date of the last change. The same date on every page: Warning. Search engines may stop trusting the dates.
- Limit per file: 50,000 addresses and 50 MB.
- No sitemap at all: Problem for more than about 50 pages or pages with few links, Idea for a small site with a good menu.

You cannot see if a sitemap was sent to the search engines. Always put this on the "Check this yourself" list.

## Missing pages
Open a made-up address.
- 404 or 410: right.
- 200 with a "not found" text, or the home page: Problem ("soft 404"). Search engines waste time on pages that do not exist, and broken links hide. From now on, find broken links by comparing pages with this "not found" page, not by status code.
- If you cannot see status codes: Not checked.

## llms.txt
A plain text file at `/llms.txt` that tells AI tools what the site is and lists its main pages.

- Missing: an Idea, never a Problem. Google Search says that it does not use this file, and that it neither helps nor harms there. Some other AI tools may read it.
- There, but wrong: a Warning. Check that it starts with one `# Name` line, has a short summary, uses `## ` sections with `- [Name](address): note` links, that every link works, that no HTML character codes stand in place of normal signs, such as an apostrophe, and that its facts match the site.
- An HTML page at that address instead of text: Warning.

When you write one, use only pages and facts that you saw:

```
# Name of the site
> One or two sentences: what it is, for whom, where.

## Main pages
- [Page name](https://full-address): what the reader finds there

## Optional
- [Less important page](https://full-address): short note
```
