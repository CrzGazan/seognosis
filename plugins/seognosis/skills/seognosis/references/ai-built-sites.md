# Sites built with AI tools or filled by automated systems

## Signs that a site was built this way
- The page source has `<div id="root"></div>` or `<div id="app"></div>` and almost no text
- Files or names with vite, lovable, gptengineer, bolt, v0, replit, base44 or framer
- Preview domains: `.lovable.app`, `.vercel.app`, `.netlify.app`, `.replit.app`, `.pages.dev`, `.web.app`
- Many posts with the same shape, published at the same hours

Say "it looks like the site was built with ..." only if you saw a sign. Building with AI is fine. The report is about what bots and people can use.

## Checks

**1. Is the page there without JavaScript?**
Compare the server code with the page on the screen.
- Main text missing from the server code: Problem. Google can usually run JavaScript, but later and not always. Tests show that most AI bots do not run it, so they see an empty page. Do not write "Google cannot see your site".
- You cannot see the server code: Not checked, plus the one-minute test from reading-pages.md.
- Fix: the pages must be sent ready from the server. Names for it: server-side rendering (SSR), static generation or prerendering. Some builders have a setting for it. Say "look for", because menus change.

**2. The same head on every page.**
The same title, description, canonical or share image on all pages: Problem. In these sites the title is often changed by JavaScript only. Then it looks right in the browser tab and wrong in the server code.

**3. Links.**
- Menu items or cards that are buttons or `div` elements with a click action: Problem. Bots follow only real links.
- Addresses such as `/#/about` for whole pages: Problem. Search engines see one page.

**4. Leftovers.** Each one is a Problem, with the exact text:
- "Lorem ipsum", "Your text here", "Company Name", example.com, 123 Main Street, 555 phone numbers
- Default titles: "Vite + React", "React App", "Create Next App", "Lovable App", "My Site", "Home"
- Default icon, or a preview domain in the canonical, sitemap, share image or schema
- Empty pages, buttons that go nowhere, social icons that link to the home page of the network
- Both the preview address and the real domain open to search engines

**5. Trust.** AI tools often fill a page with reviews, numbers and people.
- Look for names such as John Doe or Jane Smith, stock photos, "10,000+ happy clients" on a new site, five perfect reviews in one style, awards with no source.
- Always a Warning: "This looks like placeholder text. If it is real, add a source. If not, remove it." Never write that it is fake. You cannot know.
- A rating in the schema that people cannot see on the page is a Problem. It breaks Google's rules for review markup.

**6. Mass-made content.**
- Many near-identical pages (one per city or per word, only the name changes): Problem if you read them and they say the same. Google's spam rules cover pages made at scale mainly to rank.
- Posts that only retell other sites: Warning. Ask what this site can add: own tests, prices, photos, local facts, an opinion with a name.
- No author, no date, no source on advice posts: Idea, or Warning for health, money and law topics.
- For weak old posts, give one choice per page: improve, merge with a better page and redirect, or set to noindex. First check in the exports that the page has no visits and is not quoted by AI tools.

## Prompt for the builder
If the site was built with an AI tool, add a ready prompt to each fix. It must name the page, the exact new text and how to check the result:

> On `/rental`, set the page title to "..." and the meta description to "...". Set the canonical address to `https://.../rental`. These must be in the HTML that the server sends, not added later by JavaScript. Do not change anything else on the page. When done, show me the HTML head of `/rental` as the server sends it.

Put all prompts of one page into one block, so the owner pastes once per page. Put whole-site fixes into one separate prompt.
