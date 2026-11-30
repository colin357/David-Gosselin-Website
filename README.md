# My Smart Loan Officer: David Gosselin

Static website for David Gosselin, Loan Officer. *My Smart Loan Officer, Powered by loanDepot.*

## Structure

| Path | What it is |
| --- | --- |
| `index.html` | Homepage (hand-edited, except the blocks between `START`/`END` markers) |
| `faq.html` | Full mortgage FAQ (generated) |
| `guides/` | Listicle guides + guides index (generated) |
| `sitemap.xml`, `robots.txt`, `llms.txt` | Crawler / AI answer-engine files (generated) |
| `tools/content.py` | **All FAQ and guide text lives here** |
| `tools/build.py` | Generator + site config (`SITE_URL`, `UPDATED`) |

## Editing content

1. Edit `tools/content.py` (FAQ answers, guide items, sources).
2. Bump `UPDATED` / `UPDATED_HUMAN` in `tools/build.py`. Visible "last updated" dates are a freshness signal for AI engines.
3. Run `python3 tools/build.py` and commit the regenerated files.

The homepage FAQ, guide cards and JSON-LD schema are filled in from the same content, so the FAQ text and its schema never drift apart.

## Before launch

- Set `SITE_URL` in `tools/build.py` **and** the `canonical` / `og:url` tags in `index.html` to the real domain, then rebuild.
- Replace `NMLS #XXXXXXX`, phone and email placeholders.
- Have loanDepot compliance review disclaimers and educational content.
