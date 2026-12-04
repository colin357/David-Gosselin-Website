# My Smart Loan Officer: David Gosselin

Static website for David Gosselin, Loan Officer. *My Smart Loan Officer, Powered by loanDepot.*

## Structure

| Path | What it is |
| --- | --- |
| `index.html` | Homepage (hand-edited, except the blocks between `START`/`END` markers) |
| `faq.html` | Full mortgage FAQ (generated) |
| `loans/` | Loan program pages with FAQs + programs index (generated) |
| `guides/` | Listicle guides + guides index (generated) |
| `sitemap.xml`, `robots.txt`, `llms.txt` | Crawler / AI answer-engine files (generated) |
| `tools/content.py` | **All FAQ and guide text lives here** |
| `tools/programs_core.py` | **Everyday loan program pages (conventional, first-time buyer, FHA, VA, USDA, refinance, jumbo).** Update the loan limits every December. |
| `tools/programs.py` | **Specialty loan program pages (HELOC, 203(k), buydowns, etc.)** |
| `tools/build.py` | Generator + site config (`SITE_URL`, `UPDATED`) |

## Editing content

1. Edit `tools/content.py` (FAQ answers, guide items, sources) or `tools/programs_core.py` / `tools/programs.py` (loan program pages). The homepage "Loan options" rows and their order come from `HOME_ROWS` in `tools/build.py`.
2. Bump `UPDATED` / `UPDATED_HUMAN` in `tools/build.py`. Visible "last updated" dates are a freshness signal for AI engines.
3. Run `python3 tools/build.py` and commit the regenerated files.

The homepage FAQ, guide cards and JSON-LD schema are filled in from the same content, so the FAQ text and its schema never drift apart.

## Before launch

- `SITE_URL` is set to David's existing domain, mysmartloanofficer.com. If the site launches elsewhere, update it in `tools/build.py` and the `canonical` / `og:url` tags in `index.html`, then rebuild.
- Confirm David's NMLS #78347 (inferred from his CA and GA license numbers) and the license line in the footer.
- Point the old site's URLs (e.g. `/about-us/`, `/loan-programs/`, `/contact-us/`) at the new pages with 301 redirects so existing search rankings carry over.
- Have loanDepot compliance review disclaimers and educational content.
