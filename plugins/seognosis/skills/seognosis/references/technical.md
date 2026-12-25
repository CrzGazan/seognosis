# Technical checks

## One address per page
- `http` must lead to `https`. With and without `www` must lead to one version. With and without a slash at the end must not both answer 200 with the same page. Two versions that both answer 200 with no canonical: Problem.
- Redirects should take one step. Two or more steps: Problem. A permanent move should use 301 or 308. If you cannot see each step, report only what you saw.
- Redirect loops: Problem.
- Tracking addresses (`?utm_source=`, `?ref=`) should have a canonical to the clean address. For Yandex, `Clean-param` in robots.txt also helps.

## Canonical
The canonical tag says which address is the main one.
- Points to another domain, a preview or test domain, or a missing page: Problem. It can remove the page from search.
- All pages point to the home page: Problem.
- Missing: Warning if the page opens under more than one address, else Idea.
- It should be a full address and match the sitemap.

## Links
- Internal links to missing pages: Problem. Give the page that has the link and the address it points to.
- Pages in the sitemap that no page links to: Problem for important pages, Warning for others.
- Links to redirected pages: Idea to link straight to the final address.
- Links must be real links (`<a href="...">`). See ai-built-sites.md for buttons and `#` addresses.
- Link text should say what is there. "Click here" and "Read more" alone: Idea.

## Languages
- `lang` on the page must match the language of the text. Wrong: Problem.
- On a site with more than one language, each version needs `hreflang` links to all versions and to itself. They must point both ways. One-way links are ignored: Problem.
- Codes must be valid: `en`, `en-GB`, `hy`, `ru`. The code for Ukrainian is `uk`. English for the United Kingdom is `en-GB`.
- Each language needs its own address. One address that changes language by cookie or location: Problem. Bots see only one version.
- Machine-translated pages with obvious mistakes: Warning.

## Speed and phones
- One visit cannot show the speed that Google measures. Use PageSpeed Insights (pagespeed.web.dev) if you can open it. If not, put it on the "Check this yourself" list.
- **Size of the page code.** Googlebot reads only the first 2 MB of a page, counted before compression. The rest is cut off.
  - Over 2 MB: Problem. If the page builds itself from data at the end of the code, the cut can break the whole page, even if all text comes earlier. Do not write that nothing is lost.
  - 1.5 to 2 MB: Warning for that page.
  - Under 1.5 MB: no finding for the page. If many pages are over 500 KB, write one Idea for the whole site, with the number of pages and the cause. Common causes are drawings placed straight in the code and page data that is sent twice.
- Images over about 500 KB, dozens of scripts, a slow first answer: Warning with the number you saw. If the same thing is on many pages, write it once.
- Missing `viewport` tag: Problem. Text too small or cut in a phone-sized window: Problem if you saw it.
- Images without width and height, and content that jumps: Idea.

## Safe page
- No `https`, or a certificate error: Problem. A local test address is an exception.
- Files loaded over `http` on an `https` page: Problem.
- Spam links or pages that do not fit the site: Warning that the site may be hacked. Say what you saw and advise a security check.
