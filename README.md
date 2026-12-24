# Seognosis (beta)

**A free SEO + GEO check for your whole website, inside your own AI.**

Install it, say "check mysite.com", and your AI reads your site page by page. You get a full report: what is wrong, the new text ready to paste, and why.

- Works for any type of website. Made with AI-built sites in mind (Lovable, Bolt, v0, Replit and others).
- Looks at Google, Bing, Yandex and AI tools such as ChatGPT, Claude, Gemini and Perplexity.
- Checks robots.txt, sitemap, llms.txt, schema, titles, descriptions, texts, links and languages.
- Only reads. It never changes your site.
- No account, no key, no server. It runs in your AI and uses your AI limits.

## Install

### Claude app (web and desktop, all plans)

1. Open **Plugins** in the left menu. In some accounts it is called **Customize**, then **Plugins**.
2. Click **Add**, then **Add marketplace**.
3. If it asks how, choose **Add from a repository**.
4. Enter `CrzGazan/seognosis`.
5. Find **seognosis** in the list and install it.
6. Open a new chat and write: `Use Seognosis to check mysite.com`

**For the best result** use the Claude desktop app or web together with the Claude in Chrome extension. Then Claude can read your pages the way search bots get them. Without it, some parts of the report will say "Not checked".

If you cannot add a marketplace, download [`dist/seognosis-plugin.zip`](dist/seognosis-plugin.zip), then click **Add** and **Upload plugin**.

### Claude Code
```
/plugin marketplace add CrzGazan/seognosis
/plugin install seognosis@seognosis
```

### Other AIs

**ChatGPT, on the "New Plugin" page**
Download [`dist/seognosis-plugin.zip`](dist/seognosis-plugin.zip) and upload it there.

**Gemini in Chrome**
Download [`dist/seognosis-gemini.zip`](dist/seognosis-gemini.zip). Open `chrome://skills`, click Create, then Upload file.

**Any other AI**
Download [`dist/seognosis.txt`](dist/seognosis.txt), attach it to a new chat and write: "Use this file to check mysite.com".

Your AI must be able to open websites. The best results come when it can work in your browser.

## Tell us how it went

This is a beta, and your feedback makes it better. What was wrong? What was missing? What helped?

- [Send feedback on GitHub](https://github.com/CrzGazan/seognosis/issues/new?template=feedback.yml) (public, needs a free GitHub account)
- Or write to Ashot on [LinkedIn](https://www.linkedin.com/in/ashot-sanamyan)

## Tested in

| AI | Status |
|---|---|
| Claude | Main AI for this beta. Page reader tested with Claude in Chrome |
| ChatGPT | Installs as a plugin. First check done |
| Gemini | Not tested yet |
| Muse | Not tested yet |

## Good to know

- The report marks each finding as Problem, Warning, Idea or Not checked. If your AI cannot see something, it says so.
- Big sites take several rounds. Say "continue" to go on.
- Nobody can promise a ranking or a mention in AI answers. This tool does not.
- Seognosis collects nothing. Your chat follows the rules of the AI that you use.

## For developers

- The skill is in `plugins/seognosis/skills/seognosis`.
- `python3 tools/build.py` makes the packages in `dist`. `python3 tools/check.py` checks them.
- `python3 tests/serve.py` starts a made-up test site with planted mistakes on http://localhost:8099. The answers are in `tests/answer-key.md`.

## License and contact

MIT. Made by Ashot S. on [LinkedIn](https://www.linkedin.com/in/ashot-sanamyan).
