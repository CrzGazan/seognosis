# How to read a site

Use the first method that works. You can mix them.

## Method A: write a small reader and run it in the page
Use this if you can run JavaScript in a browser tab. It is the fastest, and it shows the code the server sends.

1. Open any page of the site in the browser. Stay in this tab.
2. Write a short script yourself that requests pages of this same site and reads the answer. Tell the owner in one line that you do this.

**Rules for the script**
- It only reads. It requests pages of the same site and nothing else. It sends nothing anywhere, and it saves nothing.
- It asks for each page as a visitor who is not logged in, without cookies, and it skips the browser cache. So it sees what a visitor and a bot see.
- It reads the raw HTML of the answer. It does not read the open page, because JavaScript has already changed that one.
- It asks for 3 pages at a time at most.

**What to collect for each page**
- The status code, the last address if there was a redirect, the content type and the X-Robots-Tag header
- The size of the page code in KB, before compression
- The language of the page, title, meta description, robots tag, canonical, viewport, Open Graph title and image, generator and hreflang links
- The first 15 headings from level 1 to 3
- The number of images, and the first few that have no alt attribute at all
- The types in each schema block, and whether the block is valid JSON
- Text that is hidden in the HTML
- The number of words on the whole page and in its main part
- The text of the main part. If no main part is marked, the text of the page without the menu

**What else to collect**
- All links from a page to the same site
- Every sitemap file, also the child sitemaps: its status code, how many addresses it has, how many are on another domain, and how many different dates it has. Keep the list of paths, so you can go through it in parts
- The full schema code of a page, when you need to check it

**What went wrong in tests, so avoid it**
- An empty answer often means that the tool did not wait for the script to finish. Wait for the result, or save it in the tab and read it in a second step.
- Some tools refuse answers that contain the part of an address after the question mark. Leave that part out.
- Some tools cut answers at about 1,000 characters. Send the text of a page in parts of 900 characters, and send only 5 to 10 pages at a time.
- Words in a heading that is split over two lines can stick together ("Notes forowners"). Put a space where the line breaks. Look at the page before you report such a mistake.

**How to use the result**
- The word counts and the text come from the code the server sends, before JavaScript runs. Compare them with what the open page shows. A big difference means that the page depends on JavaScript. Then open that page in the browser to read its real text and see its links and buttons.
- Before you judge or rewrite the text of a page, read all of it, not only the first part.
- Menus and pop-ups are often hidden for good reasons. Text that is hidden to fool search engines or AI tools is a Problem.
- Google stops reading the page code at 2,000 KB (2 MB).
- After a redirect you see only the last address, not each step. All other values then belong to that last page, not to the address you asked for.
- A failed request can mean that the site blocks this method. Use method B or C for those pages. It is not a finding.
- Open robots.txt and llms.txt in the browser and read them there.

## Method B: get pages with a tool that requests them
Use this if you can request a page and get its raw code, status code and headers back.
- A tool that returns only a summary or clean text does not show the raw code. Titles, descriptions, canonicals, robots tags and schema may be missing from its answer. Do not report them as missing because of that.
- If the tool runs JavaScript first, it does not show what bots see.
- If the tool cannot open `robots.txt` or the sitemap, that is a limit of the tool, not a finding. Use method A or C for them, or ask the owner (step 3 in SKILL.md).

## Method C: look at the page in the browser
Use this if you can only open pages.
- The page source view of the browser shows the code the server sends. Many AIs are not allowed to open it. Try it once.
- The page tools of a browser show the page after JavaScript. Titles and descriptions there may come from JavaScript. Say so.
- If nothing shows the server code, give the owner this one-minute test: open the page, right-click, choose "View page source", press Ctrl+F or Cmd+F, and search for a sentence that you see on the page. If it is not found, bots without JavaScript cannot see it.

## Method D: the owner pastes it
Ask for robots.txt, the sitemap address, and the source of the home page and one page of each type.

## Big sites
Open one page of each type first (home, category, product, post, contact). A mistake in a template repeats on all pages of that type. Report it once as a template problem, with the number of pages where you saw it. Each page still gets its own entry.

Do not open addresses that do something: logout, delete, add to cart, unsubscribe.
