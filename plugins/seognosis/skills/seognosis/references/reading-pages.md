# How to read a site

Use the first method that works. You can mix them.

## Method A: run a small reader in the page
Use this if you can run JavaScript in a browser tab. It is the fastest, and it shows the code the server sends.

1. Open any page of the site in the browser. Stay in this tab.
2. Run this code once. It only reads. It sends no login data, so it sees what a visitor sees.

```js
window.seoClean = (s) => s == null ? s : s.trim().replace(/\?[\w%.\[\]-]+=[^\s"'<]*/g, '');
window.seoRead = async (urls, textFrom = 0) => {
  const read = async (u) => {
    try {
      const r = await fetch(u, { credentials: 'omit', cache: 'no-store' });
      const html = await r.text();
      const d = new DOMParser().parseFromString(html, 'text/html');
      const all = (s) => [...d.querySelectorAll(s)];
      const one = (s, a) => { const e = d.querySelector(s); return e ? seoClean(a ? e.getAttribute(a) : e.textContent) : null; };
      all('br').forEach(e => e.replaceWith(' '));
      const imgs = all('img');
      const out = {
        url: u, status: r.status, endsAt: r.redirected ? seoClean(r.url) : null, type: (r.headers.get('content-type') || '').split(';')[0],
        xRobots: r.headers.get('x-robots-tag'), kb: Math.round(new TextEncoder().encode(html).length / 1000),
        lang: d.documentElement.getAttribute('lang'), title: one('head title'),
        description: one('meta[name="description" i]', 'content'), robots: one('meta[name="robots" i]', 'content'),
        canonical: one('link[rel="canonical" i]', 'href'), viewport: !!one('meta[name="viewport" i]', 'content'),
        ogTitle: one('meta[property="og:title"]', 'content'), ogImage: one('meta[property="og:image"]', 'content'),
        generator: one('meta[name="generator" i]', 'content'),
        hreflang: all('link[hreflang]').map(e => e.getAttribute('hreflang') + ' ' + seoClean(e.getAttribute('href'))).join(' | '),
        headings: all('h1,h2,h3').slice(0, 15).map(e => e.tagName + ' ' + seoClean(e.textContent).slice(0, 60)).join(' | '),
        images: imgs.length, imagesNoAlt: imgs.filter(e => !e.hasAttribute('alt')).slice(0, 5).map(e => seoClean(e.getAttribute('src') || '').slice(0, 120)).join(' | '),
        schema: all('script[type="application/ld+json"]').map(e => { try { JSON.parse(e.textContent); } catch { return 'BROKEN'; } return [...new Set([...e.textContent.matchAll(/"@type"\s*:\s*"(\w+)"/g)].map(m => m[1]))].join(','); }).join(' | ')
      };
      out.hiddenText = all('body [hidden], body [style*="display:none" i], body [style*="display: none" i]').map(e => seoClean(e.textContent).slice(0, 150)).filter(Boolean).slice(0, 4).join(' | ');
      all('script,style,noscript,template,svg,nav').forEach(e => e.remove());
      const textOf = (root) => {
        const parts = [], walk = d.createTreeWalker(root, NodeFilter.SHOW_TEXT);
        while (walk.nextNode()) parts.push(walk.currentNode.nodeValue);
        return seoClean(parts.join(' ').replace(/\s+/g, ' '));
      };
      const count = (s) => s ? s.split(' ').length : 0;
      const page = textOf(d.body || d.documentElement), main = d.querySelector('main, [role="main"], article');
      const text = main ? textOf(main) : page;
      out.wordsOnPage = count(page);
      out.wordsInMain = main ? count(text) : null;
      out.text = text.slice(textFrom, textFrom + 900);
      return out;
    } catch (e) { return { url: u, error: String(e) }; }
  };
  const res = [];
  for (let i = 0; i < urls.length; i += 3) res.push(...await Promise.all(urls.slice(i, i + 3).map(read)));
  return res;
};
window.seoLinks = async (u) => {
  const r = await fetch(u, { credentials: 'omit', cache: 'no-store' });
  const d = new DOMParser().parseFromString(await r.text(), 'text/html');
  return [...new Set([...d.querySelectorAll('a[href]')].map(e => { try { return new URL(e.getAttribute('href'), r.url); } catch { return null; } })
    .filter(x => x && x.origin === location.origin).map(x => x.pathname))];
};
window.seoSchema = async (u, from = 0) => {
  const r = await fetch(u, { credentials: 'omit', cache: 'no-store' });
  const d = new DOMParser().parseFromString(await r.text(), 'text/html');
  return [...d.querySelectorAll('script[type="application/ld+json"]')].map(e => seoClean(e.textContent).slice(from, from + 900));
};
window.seoMaps = async (start) => {
  const seen = new Set(), out = [];
  const go = async (u) => {
    const path = new URL(u, location.origin).pathname;
    if (seen.has(path) || seen.size > 50) return;
    seen.add(path);
    const r = await fetch(path, { credentials: 'omit', cache: 'no-store' });
    const x = new DOMParser().parseFromString(await r.text(), 'text/xml');
    const urls = [...x.querySelectorAll('url > loc, sitemap > loc')].map(e => new URL(e.textContent.trim()));
    const days = new Set([...x.querySelectorAll('lastmod')].map(e => e.textContent.slice(0, 10))).size;
    window.seoPaths = Object.assign(window.seoPaths || {}, { [path]: urls.map(a => a.pathname) });
    out.push({ file: path, status: r.status, addresses: urls.length, otherDomains: urls.filter(a => a.origin !== location.origin).length, differentDates: days });
    if (x.querySelector('sitemapindex')) for (const a of urls) await go(a);
  };
  await go(start);
  return out;
};
'ready'
```

3. Then call it with short commands in the same tab:

| Command | What you get |
|---|---|
| `await seoMaps('/sitemap.xml')` | Every sitemap file, how many addresses it has, and on how many different dates |
| `seoPaths['/sitemap.xml'].slice(0, 50)` | The paths in one sitemap file, 50 at a time |
| `await seoRead(['/', '/about'])` | The facts of each page. Send 5 to 10 at a time |
| `await seoRead(['/about'], 900)` | The next 900 characters of the text |
| `await seoLinks('/')` | All links from one page to the same site |
| `await seoSchema('/')` | The schema code of one page |

How to use the result:
- If you get an empty answer or `{}`, the tool did not wait. Put `await` in front. If `await` is not allowed, run `seoRead([...]).then(r => window.seoResult = r)`, and then read `seoResult`.
- If your tool returns only text, use `JSON.stringify(...)` around the command. If it cuts long answers, send fewer pages.
- `wordsOnPage`, `wordsInMain` and `text` come from the code the server sends, before JavaScript runs. Compare them with what the open page shows. A big difference means that the page depends on JavaScript. Then open that page in the browser to read its real text and see its links and buttons.
- `text` is the main part of the page, or the whole page without the menu if no main part is marked. It shows 900 characters. Before you judge or rewrite the text of a page, read all of it.
- `text` also holds hidden text, and `hiddenText` shows some of it. Menus and pop-ups are often hidden for good reasons. Text that is hidden to fool search engines or AI tools is a Problem.
- `kb` is the size of the page code before compression. Google stops at 2,000 (2 MB).
- `endsAt` shows only the last address of a redirect, not each step. Then all other values belong to that last page, not to the address you asked for.
- Parts of an address after `?` are left out, because some tools refuse such answers.
- `error` can mean that the site blocks this method. Use method B or C for those pages. It is not a finding.
- Words in `headings` can stick together ("Notes forowners") when the page puts them on separate lines. That comes from the reader. Look at the page before you report it.
- Open robots.txt and llms.txt in the browser and read them there.

## Method B: get pages with a shell or a fetch tool
Use this if you can request a page and get its raw code, status code and headers back.
- A tool that returns only a summary or clean text does not show the raw code. Titles, descriptions, canonicals, robots tags and schema may be missing from its answer. Do not report them as missing because of that.
- If the tool runs JavaScript first, it does not show what bots see.
- If the tool cannot open `robots.txt` or the sitemap, that is a limit of the tool, not a finding. Use method A or C for them, or ask the owner (step 3 in SKILL.md).

## Method C: look at the page in the browser
Use this if you can only open pages.
- `view-source:https://site.com/page` shows the code the server sends. Many AIs are not allowed to open it. Try it once.
- The page tools of a browser show the page after JavaScript. Titles and descriptions there may come from JavaScript. Say so.
- If nothing shows the server code, give the owner this one-minute test: open the page, right-click, choose "View page source", press Ctrl+F or Cmd+F, and search for a sentence that you see on the page. If it is not found, bots without JavaScript cannot see it.

## Method D: the owner pastes it
Ask for robots.txt, the sitemap address, and the source of the home page and one page of each type.

## Big sites
Open one page of each type first (home, category, product, post, contact). A mistake in a template repeats on all pages of that type. Report it once as a template problem, with the number of pages where you saw it. Each page still gets its own entry.

Do not open addresses that do something: logout, delete, add to cart, unsubscribe.
