# Seognosis (beta)

A free SEO + GEO check for your whole website, inside your own AI.

Say "Use Seognosis to check mysite.com". Claude reads the site page by page and writes a full report: what is wrong, the new text ready to paste, and why. It covers Google, Bing, Yandex and AI tools such as ChatGPT, Claude, Gemini and Perplexity. It works for any type of website and has extra checks for sites built with AI tools.

## What it does

- Opens public pages of the website that you name, and its robots.txt, sitemap and llms.txt
- Checks access for search engines and AI bots, technical points, content, schema and AI answers
- Searches the web for the main topics of the site, if web search is on
- Marks each finding as Problem, Warning, Idea or Not checked

## Good to know

- It only reads. It never changes your website, sends forms or logs in.
- It is made of instructions only. It has no server, no hooks and no programs that run by themselves.
- If Claude in Chrome is on, Claude may run a small read-only script in the browser tab. It opens pages of the same website without your login. The full script is in `skills/seognosis/references/reading-pages.md`.
- Seognosis collects nothing and sends nothing to its author.
- The report ends with the contact of the author and a link for feedback.
- Big sites take several rounds. Say "continue" to go on.
- Nobody can promise a ranking or a mention in AI answers.

## Examples

- "Use Seognosis to check mysite.com"
- "Why is my Lovable site not on Google? Use Seognosis"
- "Check only my blog with Seognosis"

## Help and feedback

https://github.com/CrzGazan/seognosis/issues

License: MIT
