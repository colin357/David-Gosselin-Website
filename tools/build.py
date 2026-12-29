"""Static generator for the FAQ page, guides, sitemap, robots.txt and llms.txt.

Usage:  python3 tools/build.py
Content lives in tools/content.py. index.html is hand-authored and not
generated, but its nav/footer should be kept in step with the templates here.

AEO notes baked into every generated page:
  - Answer-first summary ("Quick answer") at the top, quotable on its own
  - Question-shaped or numbered headings, real <ol>/<dl> markup
  - Named author, visible "Last updated" date, links to primary sources
  - JSON-LD: Article / ItemList / FAQPage / BreadcrumbList
"""
import html
import json
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from content import FAQ_GROUPS, GOOGLE_REVIEWS, GUIDES, REVIEWS, SOURCES  # noqa: E402
from programs import PROGRAMS as SPECIALTY_PROGRAMS, PROGRAM_SOURCES  # noqa: E402
from programs_core import CORE_PROGRAMS, CORE_SOURCES  # noqa: E402

# Homepage loan panels, in display order: (group, [(slug, one-line blurb)]).
# Every program page appears here, and this order drives loans/index.html.
HOME_ROWS = [
    ("Buying a home", [
        ("conventional-home-purchase-loan", "Conventional financing with flexible down payment options."),
        ("first-time-homebuyer-loans", "Low down payment programs and a step-by-step walkthrough."),
        ("accesszero-fha-down-payment-assistance", "FHA loan plus 3.5% or 5% down payment assistance."),
        ("fha-temporary-buydown", "Seller-paid lower payments for your first years."),
    ]),
    ("Government-backed", [
        ("fha-loan", "3.5% down and more flexible credit guidelines."),
        ("va-loan", "Often no down payment for eligible veterans and service members."),
        ("usda-loan", "Zero down in qualifying rural and suburban areas."),
        ("fha-203k-renovation-loan", "Buy or refinance and finance repairs in one loan."),
        ("fha-manufactured-home-loan", "FHA financing for HUD Code homes on a permanent foundation."),
    ]),
    ("Refinance & specialty", [
        ("mortgage-refinance", "Lower your rate, shorten your term or cash out."),
        ("heloc", "A line of credit up to $1 million that keeps your first mortgage."),
        ("jumbo-loan", "Financing above conforming limits for higher-priced homes."),
        ("foreign-national-mortgage", "U.S. property financing for international buyers."),
    ]),
]
_by_slug = {p["slug"]: p for p in CORE_PROGRAMS + SPECIALTY_PROGRAMS}
PROGRAMS = [_by_slug[s] for _, rows in HOME_ROWS for s, _ in rows]
assert len(PROGRAMS) == len(_by_slug), "every program must be listed in HOME_ROWS"

# How each program reads mid-sentence: "Is ___ right for you?"
_ASK = {
    "conventional-home-purchase-loan": "a conventional loan",
    "first-time-homebuyer-loans": "a first-time buyer program",
    "accesszero-fha-down-payment-assistance": "AccessZero",
    "fha-temporary-buydown": "an FHA buydown",
    "fha-loan": "an FHA loan",
    "va-loan": "a VA loan",
    "usda-loan": "a USDA loan",
    "fha-203k-renovation-loan": "an FHA 203(k) loan",
    "fha-manufactured-home-loan": "an FHA manufactured home loan",
    "mortgage-refinance": "refinancing",
    "heloc": "a HELOC",
    "jumbo-loan": "a jumbo loan",
    "foreign-national-mortgage": "a foreign national mortgage",
}
# On-page headline (short) and the one-line benefit under it. The longer,
# keyword-rich "title" in the program data is still used for <title> and schema.
_HEAD = {
    "conventional-home-purchase-loan": ("Conventional Loans", "Buy with as little as 3% down, and drop mortgage insurance once you reach 20% equity."),
    "first-time-homebuyer-loans": ("First-Time Homebuyer Loans", "Your first home with 0% to 3.5% down, and a clear path from pre-approval to keys."),
    "accesszero-fha-down-payment-assistance": ("AccessZero Down Payment Assistance", "An FHA loan with 3.5% or 5% of the price covered for your down payment."),
    "fha-temporary-buydown": ("FHA 2-1 Buydown", "Lower payments for your first one to three years, paid for by the seller."),
    "fha-loan": ("FHA Loans", "Buy with 3.5% down and more flexible credit guidelines than most loans."),
    "va-loan": ("VA Loans", "$0 down and no monthly mortgage insurance for those who served."),
    "usda-loan": ("USDA Loans", "$0 down for homes in eligible rural and suburban areas."),
    "fha-203k-renovation-loan": ("FHA 203(k) Renovation Loans", "Buy or refinance a home and finance the renovation in one loan."),
    "fha-manufactured-home-loan": ("FHA Manufactured Home Loans", "FHA financing for manufactured homes on a permanent foundation."),
    "mortgage-refinance": ("Refinancing", "Lower your rate, shorten your term or turn your equity into cash."),
    "heloc": ("HELOC", "Tap up to $1 million in equity and keep your low first-mortgage rate."),
    "jumbo-loan": ("Jumbo Loans", "Financing for homes above the $855,400 conforming loan limit."),
    "foreign-national-mortgage": ("Foreign National Mortgages", "Financing for U.S. vacation and investment homes when you live abroad."),
}
for _p in PROGRAMS:
    _p["ask"] = _ASK[_p["slug"]]
    _p["h1"], _p["tagline"] = _HEAD[_p["slug"]]

SOURCES = {**SOURCES, **PROGRAM_SOURCES, **CORE_SOURCES}

ROOT = pathlib.Path(__file__).resolve().parent.parent

# ---- Site config: update SITE_URL to the real domain before launch ----
SITE_URL = "https://www.davidgosselinhomeloans.com"
UPDATED = "2026-12-29"
UPDATED_HUMAN = "December 29, 2026"
AUTHOR = "David Gosselin"
BRAND = "My Smart Loan Officer"
PHONE = "(303) 204-0193"
ADDRESS = "1000 S Pine Island Rd, Suite 222, Plantation, FL 33324"
LICENSES = "CA LIC# CA-CA-DBO78347 | CO LIC# CO-100007523 | FL LIC# FL-LO3563 | GA LIC# GA-78347"
PHONE_TEL = "+13032040193"
APPLY_URL = "https://apply.loandepot.com/mortgage/welcome?LO=1&refid=f2dda012-8767-428e-96bc-d3b0fa92d7a1&source=cookied-lo-apply&leadsource=Organic&ldec=Organic"

e = html.escape


def ld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, indent=2) + "</script>"


PERSON = {
    "@type": "Person",
    "@id": f"{SITE_URL}/#david",
    "name": AUTHOR,
    "jobTitle": "Loan Officer",
    "url": f"{SITE_URL}/",
    "image": f"{SITE_URL}/assets/david-gosselin-headshot.png",
    "worksFor": {"@type": "Organization", "name": "loanDepot", "url": "https://www.loandepot.com"},
    "brand": {"@type": "Brand", "name": BRAND},
    "email": "mailto:david@mysmartloanofficer.com",
    "telephone": "+1-303-204-0193",
    "alumniOf": {"@type": "CollegeOrUniversity", "name": "University of Colorado Colorado Springs"},
    "birthPlace": {"@type": "Place", "name": "Miami, Florida"},
    "award": [
        "Ranked #11 nationally for FHA/VA closed loan volume, Mortgage Originator Magazine (2005)",
        "Ranked #47 nationally for FHA/VA closed loan volume, Mortgage Originator Magazine (2004)",
    ],
    "areaServed": [{"@type": "State", "name": n} for n in ["Florida", "California", "Colorado", "Georgia"]],
    "identifier": {"@type": "PropertyValue", "propertyID": "NMLS", "value": "78347"},
}
AREAS = ["Florida", "Miami", "Fort Lauderdale", "West Palm Beach", "Sarasota", "Bradenton"]
PUBLISHER = {
    "@type": "Organization",
    "name": f"{BRAND}, Powered by loanDepot",
    "url": f"{SITE_URL}/",
    "logo": f"{SITE_URL}/assets/my-smart-loan-officer-logo.png",
}


def breadcrumbs(trail):
    return {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": n, "item": f"{SITE_URL}/{u}"}
            for i, (n, u) in enumerate(trail)
        ],
    }


def faq_ld(pairs):
    return {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
            for q, a in pairs
        ],
    }


# ---------------------------------------------------------------- layout
GOOGLE_G = '<svg viewBox="0 0 48 48" class="h-9 w-9 flex-none" aria-hidden="true"><path fill="#EA4335" d="M24 9.5c3.54 0 6.71 1.22 9.21 3.6l6.85-6.85C35.9 2.38 30.47 0 24 0 14.62 0 6.51 5.38 2.56 13.22l7.98 6.19C12.43 13.72 17.74 9.5 24 9.5z"/><path fill="#4285F4" d="M46.98 24.55c0-1.57-.15-3.09-.38-4.55H24v9.02h12.94c-.58 2.96-2.26 5.48-4.78 7.18l7.73 6c4.51-4.18 7.09-10.36 7.09-17.65z"/><path fill="#FBBC05" d="M10.53 28.59c-.48-1.45-.76-2.99-.76-4.59s.27-3.14.76-4.59l-7.98-6.19C.92 16.46 0 20.12 0 24c0 3.88.92 7.54 2.56 10.78l7.97-6.19z"/><path fill="#34A853" d="M24 48c6.48 0 11.93-2.13 15.89-5.81l-7.73-6c-2.15 1.45-4.92 2.3-8.16 2.3-6.26 0-11.57-4.22-13.47-9.91l-7.98 6.19C6.51 42.62 14.62 48 24 48z"/></svg>'


def stars(n=5, cls="h-4 w-4"):
    star = f'<svg class="{cls} text-amber-400" viewBox="0 0 20 20" fill="currentColor" aria-hidden="true"><path d="M9.05 2.93c.3-.92 1.6-.92 1.9 0l1.07 3.29a1 1 0 0 0 .95.69h3.46c.97 0 1.37 1.24.59 1.81l-2.8 2.03a1 1 0 0 0-.36 1.12l1.07 3.29c.3.92-.76 1.69-1.54 1.12l-2.8-2.03a1 1 0 0 0-1.18 0l-2.8 2.03c-.78.57-1.84-.2-1.54-1.12l1.07-3.29a1 1 0 0 0-.36-1.12l-2.8-2.03c-.78-.57-.38-1.81.59-1.81h3.46a1 1 0 0 0 .95-.69l1.07-3.29z"/></svg>'
    return f'<span class="flex">{star * n}</span>'


def review_badge():
    """Floating Google rating badge (bottom-left), dismissible for the session."""
    g = GOOGLE_REVIEWS
    count = f'{g["count"]} reviews' if g.get("count") else "Google reviews"
    return f"""<div id="gReviewBadge" class="pointer-events-none fixed bottom-4 left-4 z-50 translate-y-4 opacity-0 transition-all duration-500 sm:bottom-6 sm:left-6" role="complementary" aria-label="Google rating">
  <div class="pointer-events-auto relative flex items-center gap-3 rounded-2xl bg-white py-3 pl-4 pr-5 shadow-xl shadow-stone-900/15 ring-1 ring-stone-200 sm:gap-4 sm:py-4 sm:pl-5 sm:pr-6">
    {GOOGLE_G}
    <div>
      <div class="flex items-center gap-2"><span class="text-2xl font-bold leading-none tracking-tight">{e(g["rating"])}</span>{stars(5, "h-4 w-4 sm:h-5 sm:w-5")}<span class="sr-only">out of 5 stars on Google</span></div>
      <p class="mt-1 text-sm text-stone-500"><a href="{e(g["profile_url"])}" target="_blank" rel="noopener" class="hover:underline">{e(count)}</a> · <a href="{e(g["review_url"])}" target="_blank" rel="noopener" class="font-medium text-[#1a73e8] hover:underline">Leave a review</a></p>
    </div>
    <button type="button" aria-label="Close" class="absolute -right-2.5 -top-2.5 grid h-7 w-7 place-items-center rounded-full bg-ink text-white shadow transition-colors hover:bg-ink-soft" onclick="document.getElementById('gReviewBadge').remove();try{{sessionStorage.setItem('gBadgeClosed','1')}}catch(_){{}}"><svg class="h-3.5 w-3.5" fill="none" viewBox="0 0 24 24" stroke="currentColor" stroke-width="3"><path stroke-linecap="round" d="M6 6l12 12M18 6 6 18"/></svg></button>
  </div>
</div>
<script>(function(){{var b=document.getElementById('gReviewBadge');try{{if(sessionStorage.getItem('gBadgeClosed')){{b.remove();return}}}}catch(_){{}}setTimeout(function(){{b.classList.remove('opacity-0','translate-y-4')}},1500)}})();</script>"""


def reviews_section():
    """Homepage reviews block. Empty (and hidden) until REVIEWS has real entries."""
    if not REVIEWS:
        return "    <!-- Add real Google reviews to REVIEWS in tools/content.py to show this section. -->"
    g = GOOGLE_REVIEWS
    cards = "\n".join(
        f"""        <figure class="flex flex-col rounded-2xl bg-white p-6 ring-1 ring-stone-200">
          {stars(r.get("stars", 5))}
          <blockquote class="mt-4 flex-1 leading-relaxed text-stone-700">&ldquo;{e(r["text"])}&rdquo;</blockquote>
          <figcaption class="mt-5 flex items-center justify-between text-sm"><span class="font-semibold">{e(r["name"])}</span>{('<span class="text-stone-400">' + e(r["date"]) + '</span>') if r.get("date") else '<span class="flex items-center gap-1.5 text-xs text-stone-400">' + GOOGLE_G.replace('h-9 w-9', 'h-4 w-4') + 'Google review</span>'}</figcaption>
        </figure>"""
        for r in REVIEWS[:6]
    )
    count = f' from {g["count"]} reviews' if g.get("count") else ""
    return f"""    <section id="reviews" class="bg-stone-50 py-20">
      <div class="mx-auto max-w-6xl px-4 sm:px-6">
        <div class="flex flex-col gap-4 sm:flex-row sm:items-end sm:justify-between">
          <div>
            <p class="text-sm font-semibold uppercase tracking-wider text-lime-700">Reviews</p>
            <h2 class="mt-2 text-3xl font-bold tracking-tight sm:text-4xl">What clients say about working with David.</h2>
            <p class="mt-3 flex items-center gap-2 text-stone-600">{stars(5)} <span><strong class="text-stone-900">{e(g["rating"])}</strong> on Google{e(count)}</span></p>
          </div>
          <div class="flex gap-3 text-sm">
            <a href="{e(g["profile_url"])}" target="_blank" rel="noopener" class="rounded-md border border-stone-300 px-4 py-2.5 font-semibold hover:bg-white">Read all reviews</a>
            <a href="{e(g["review_url"])}" target="_blank" rel="noopener" class="rounded-md bg-ink px-4 py-2.5 font-semibold text-white hover:bg-ink-soft">Leave a review</a>
          </div>
        </div>
        <div class="mt-10 grid gap-6 md:grid-cols-2 lg:grid-cols-3">
{cards}
        </div>
      </div>
    </section>"""


def page(*, root, path, title, description, body, schema, og_type="article", og_image=None):
    canonical = f"{SITE_URL}/{path}"
    return f"""<!doctype html>
<html lang="en" class="scroll-smooth">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>{e(title)} | {BRAND}</title>
  <meta name="description" content="{e(description)}" />
  <meta name="author" content="{AUTHOR}" />
  <link rel="canonical" href="{canonical}" />
  <meta property="og:type" content="{og_type}" />
  <meta property="og:title" content="{e(title)}" />
  <meta property="og:description" content="{e(description)}" />
  <meta property="og:url" content="{canonical}" />
  <meta property="og:image" content="{og_image or SITE_URL + '/assets/david-gosselin-headshot.png'}" />
  <meta property="article:modified_time" content="{UPDATED}" />
  <link rel="icon" href="{root}assets/favicon.png" type="image/png" />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet" />
  <script src="https://cdn.tailwindcss.com/3.4.16"></script>
  <script>
    tailwind.config = {{ theme: {{ extend: {{
      fontFamily: {{ sans: ['Inter', 'ui-sans-serif', 'system-ui', 'sans-serif'] }},
      colors: {{ ink: {{ DEFAULT: '#222222', soft: '#2e2e2e' }}, lime: {{ DEFAULT: '#AFE321', 600: '#97C716', 700: '#5E7D0A', 50: '#F6FCE6' }} }},
    }} }} }};
  </script>
  {schema}
</head>
<body class="bg-stone-50 font-sans text-stone-900 antialiased">
{nav(root)}
<main>
{body}
{cta(root)}
</main>
{footer(root)}
<script>document.getElementById('yr').textContent = new Date().getFullYear();</script>
{review_badge()}
</body>
</html>
"""


def nav(root):
    return f"""<header class="sticky top-0 z-40 border-b border-white/10 bg-ink/95 backdrop-blur">
  <nav class="mx-auto flex max-w-6xl items-center justify-between px-4 py-3 sm:px-6" aria-label="Main">
    <a href="{root}index.html" class="flex items-center gap-3">
      <img src="{root}assets/my-smart-loan-officer-logo.png" alt="" width="256" height="256" class="h-11 w-11" />
      <span class="leading-tight">
        <span class="block text-sm font-semibold text-white">{BRAND}</span>
        <span class="mt-1 flex items-center gap-1.5 text-[11px] text-stone-400">Powered by <img src="{root}assets/loandepot-logo-white.png" alt="loanDepot" width="184" height="37" class="h-3.5 w-auto" /></span>
      </span>
    </a>
    <div class="hidden items-center gap-8 text-sm text-stone-300 md:flex">
      <a href="{root}loans/index.html" class="transition-colors duration-150 hover:text-white">Loan Programs</a>
      <a href="{root}guides/index.html" class="transition-colors duration-150 hover:text-white">Guides</a>
      <a href="{root}faq.html" class="transition-colors duration-150 hover:text-white">FAQ</a>
      <a href="{root}index.html#calculator" class="transition-colors duration-150 hover:text-white">Calculator</a>
    </div>
    <a href="{e(APPLY_URL)}" target="_blank" rel="noopener" class="rounded-md bg-lime px-4 py-2 text-sm font-semibold text-ink transition-colors duration-150 hover:bg-lime-600">Apply Now</a>
  </nav>
</header>"""


def cta(root):
    return f"""<section class="relative overflow-hidden bg-ink py-16 text-white">
  <div class="relative mx-auto flex max-w-4xl flex-col items-center gap-6 px-4 text-center sm:px-6">
    <img src="{root}assets/david-gosselin-headshot.png" alt="David Gosselin" width="200" height="200" class="h-20 w-20 rounded-full ring-4 ring-lime" />
    <h2 class="text-2xl font-bold tracking-tight sm:text-3xl">Have a question about your situation?</h2>
    <p class="max-w-xl leading-relaxed text-stone-300">Get a straight answer from David Gosselin, your Smart Loan Officer, powered by loanDepot.</p>
    <div class="flex flex-col gap-3 sm:flex-row">
      <a href="{e(APPLY_URL)}" target="_blank" rel="noopener" class="rounded-md bg-lime px-6 py-3 font-semibold text-ink transition-colors duration-150 hover:bg-lime-600">Apply Now</a>
      <a href="tel:{PHONE_TEL}" class="rounded-md border border-white/20 px-6 py-3 font-semibold text-white transition-colors duration-150 hover:bg-white/10">Call {PHONE}</a>
    </div>
  </div>
</section>"""


def footer(root):
    return f"""<footer class="bg-stone-950 text-stone-400">
  <div class="mx-auto max-w-6xl px-4 py-12 sm:px-6">
    <div class="flex flex-col gap-8 md:flex-row md:items-start md:justify-between">
      <div>
        <p class="text-lg font-bold tracking-tight text-white">{BRAND}</p>
        <p class="mt-1 text-sm">{AUTHOR} · Loan Officer · NMLS #78347</p>
        <p class="mt-1 text-sm"><a href="tel:{PHONE_TEL}" class="hover:text-white">{PHONE}</a> · <a href="mailto:david@mysmartloanofficer.com" class="hover:text-white">david@mysmartloanofficer.com</a></p>
        <p class="mt-1 text-sm">{ADDRESS}</p>
      </div>
      <nav class="grid grid-cols-2 gap-x-10 gap-y-2 text-sm" aria-label="Footer">
        <a href="{root}index.html" class="hover:text-white">Home</a>
        <a href="{root}loans/index.html" class="hover:text-white">Loan Programs</a>
        <a href="{root}faq.html" class="hover:text-white">Mortgage FAQ</a>
        <a href="{root}guides/index.html" class="hover:text-white">Homebuyer Guides</a>
        <a href="{root}index.html#calculator" class="hover:text-white">Payment Calculator</a>
      </nav>
      <div class="flex items-center gap-3">
        <span class="text-xs">Powered by</span>
        <span class="rounded-md bg-white px-3 py-2"><img src="{root}assets/loandepot-logo.png" alt="loanDepot" width="184" height="37" class="h-5 w-auto" /></span>
      </div>
    </div>
    <div class="mt-10 border-t border-white/10 pt-6 text-xs leading-relaxed text-stone-500">
      <p class="mb-3 text-stone-400">{AUTHOR} NMLS #78347 · {LICENSES}</p>
      <p>loanDepot.com, LLC NMLS ID 174457 (<a href="https://www.nmlsconsumeraccess.org" class="underline hover:text-stone-300" target="_blank" rel="noopener">www.nmlsconsumeraccess.org</a>). Equal Housing Opportunity. Not all applicants will qualify. Loan programs, rates, terms and conditions are subject to change without notice and are subject to credit approval and underwriting guidelines. This is not a commitment to lend. Content is for general education and is not financial or tax advice.</p>
      <p class="mt-3">&copy; <span id="yr"></span> {AUTHOR}. All rights reserved.</p>
    </div>
  </div>
</footer>"""


def photo_url(name):
    return f"{SITE_URL}/assets/photos/{name}.webp"


def cover(root, image):
    name, alt = image
    return f"""<figure class="mt-8 overflow-hidden rounded-2xl bg-stone-200">
  <img src="{root}assets/photos/{name}.webp" srcset="{root}assets/photos/{name}-sm.webp 720w, {root}assets/photos/{name}.webp 1600w" sizes="(min-width: 768px) 768px, 100vw" alt="{e(alt)}" width="1600" height="900" fetchpriority="high" class="aspect-[16/9] w-full object-cover" />
</figure>"""


def thumb(root, image, extra=""):
    name, alt = image
    return f'<img src="{root}assets/photos/{name}-sm.webp" alt="{e(alt)}" width="720" height="405" loading="lazy" class="aspect-[16/9] w-full object-cover transition-transform duration-300 group-hover:scale-[1.03] {extra}" />'


def byline(root):
    return f"""<div class="mt-6 flex items-center gap-3 text-sm">
  <img src="{root}assets/david-gosselin-headshot.png" alt="" width="200" height="200" class="h-10 w-10 rounded-full" />
  <p class="leading-tight"><span class="font-semibold text-stone-900">By {AUTHOR}</span><br />
  <span class="text-stone-500">Loan Officer, {BRAND} · Updated <time datetime="{UPDATED}">{UPDATED_HUMAN}</time></span></p>
</div>"""


def crumbs_html(root, trail):
    parts = []
    for i, (name, url) in enumerate(trail):
        if i == len(trail) - 1:
            parts.append(f'<span class="text-stone-500" aria-current="page">{e(name)}</span>')
        else:
            parts.append(f'<a href="{root}{url or "index.html"}" class="hover:text-stone-900">{e(name)}</a>')
    return '<nav aria-label="Breadcrumb" class="text-sm text-stone-400">' + ' <span class="mx-1">/</span> '.join(parts) + "</nav>"


def quick_answer(text):
    return f"""<div class="mt-8 rounded-xl border-l-4 border-lime bg-white p-6 shadow-sm">
  <p class="text-xs font-semibold uppercase tracking-wider text-lime-700">Quick answer</p>
  <p class="mt-2 text-lg leading-relaxed text-stone-800">{e(text)}</p>
</div>"""


def sources_html(keys):
    lis = "".join(
        f'<li><a href="{SOURCES[k][1]}" target="_blank" rel="noopener" class="underline decoration-stone-300 underline-offset-2 hover:text-stone-900">{e(SOURCES[k][0])}</a></li>'
        for k in keys
    )
    return f"""<aside class="mt-12 border-t border-stone-200 pt-6 text-sm text-stone-500">
  <h2 class="font-semibold text-stone-900">Sources</h2>
  <ul class="mt-2 list-disc space-y-1 pl-5">{lis}</ul>
  <p class="mt-3 text-xs text-stone-400">Program guidelines change. Confirm current requirements with your loan officer.</p>
</aside>"""


# ---------------------------------------------------------------- pages
def build_faq():
    all_pairs = [p for _, pairs in FAQ_GROUPS for p in pairs]
    toc = "".join(
        f'<a href="#{slug(g)}" class="rounded-full border border-stone-200 bg-white px-3 py-1 text-sm hover:bg-stone-50">{e(g)}</a>'
        for g, _ in FAQ_GROUPS
    )
    groups = []
    for g, pairs in FAQ_GROUPS:
        qs = "".join(
            f"""<details class="group rounded-xl border border-stone-200 bg-white p-5 open:shadow-sm" open>
  <summary class="flex cursor-pointer list-none items-start justify-between gap-4">
    <h3 class="font-semibold">{e(q)}</h3>
    <span class="mt-1 text-stone-400 transition-transform duration-200 group-open:rotate-45">+</span>
  </summary>
  <p class="mt-3 leading-relaxed text-stone-600">{e(a)}</p>
</details>"""
            for q, a in pairs
        )
        groups.append(f'<section id="{slug(g)}" class="mt-12 scroll-mt-24"><h2 class="text-2xl font-bold tracking-tight">{e(g)}</h2><div class="mt-6 space-y-3">{qs}</div></section>')

    trail = [("Home", ""), ("Mortgage FAQ", "faq.html")]
    body = f"""<article class="mx-auto max-w-3xl px-4 py-12 sm:px-6">
  {crumbs_html("", trail)}
  <h1 class="mt-6 text-4xl font-extrabold tracking-tight sm:text-5xl">Mortgage FAQ: Answers From a Loan Officer</h1>
  <p class="mt-4 text-lg leading-relaxed text-stone-600">Straight answers to the questions homebuyers and homeowners ask most about pre-approval, down payments, loan programs and refinancing.</p>
  {byline("")}
  <div class="mt-8 flex flex-wrap gap-2">{toc}</div>
  {''.join(groups)}
  {sources_html(["cfpb", "hud", "va", "usda", "fhfa"])}
</article>"""
    schema = "\n  ".join([
        ld(faq_ld(all_pairs)),
        ld(breadcrumbs(trail)),
    ])
    out = page(root="", path="faq.html", title="Mortgage FAQ: Answers From a Loan Officer",
               description="Answers to the most common mortgage questions: pre-approval, credit scores, down payments, PMI, FHA vs conventional, VA loans and refinancing.",
               body=body, schema=schema, og_type="website")
    (ROOT / "faq.html").write_text(out)


def build_guide(g):
    root = "../"
    path = f"guides/{g['slug']}.html"
    trail = [("Home", ""), ("Guides", "guides/index.html"), (g["title"], path)]
    items = "".join(
        f"""<li class="relative pl-14">
  <span class="absolute left-0 top-0 grid h-10 w-10 place-items-center rounded-lg bg-ink text-sm font-bold text-lime" aria-hidden="true">{i:02d}</span>
  <h2 class="text-xl font-semibold tracking-tight">{i}. {e(h)}</h2>
  <p class="mt-2 leading-relaxed text-stone-600">{e(b)}</p>
</li>"""
        for i, (h, b) in enumerate(g["items"], 1)
    )
    faqs = ""
    if g.get("faqs"):
        faqs = '<section class="mt-14"><h2 class="text-2xl font-bold tracking-tight">Related questions</h2><div class="mt-6 space-y-6">' + "".join(
            f'<div><h3 class="font-semibold">{e(q)}</h3><p class="mt-2 leading-relaxed text-stone-600">{e(a)}</p></div>'
            for q, a in g["faqs"]
        ) + "</div></section>"
    related = "".join(
        f'<li><a href="{o["slug"]}.html" class="font-medium underline decoration-lime decoration-2 underline-offset-4 hover:text-stone-600">{e(o["title"])}</a></li>'
        for o in GUIDES if o["slug"] != g["slug"]
    )
    body = f"""<article class="mx-auto max-w-3xl px-4 py-12 sm:px-6">
  {crumbs_html(root, trail)}
  <h1 class="mt-6 text-4xl font-extrabold tracking-tight sm:text-5xl">{e(g['title'])}</h1>
  {byline(root)}
  {cover(root, g['image'])}
  {quick_answer(g['tldr'])}
  <ol class="mt-12 space-y-10">{items}</ol>
  {faqs}
  {sources_html(g['sources'])}
  <section class="mt-12 rounded-xl bg-white p-6 ring-1 ring-stone-200">
    <h2 class="font-semibold">More guides</h2>
    <ul class="mt-3 space-y-2 text-sm">{related}</ul>
    <p class="mt-4 text-sm"><a href="{root}faq.html" class="font-medium underline decoration-lime decoration-2 underline-offset-4">See all mortgage FAQs</a></p>
  </section>
</article>"""
    url = f"{SITE_URL}/{path}"
    article = {
        "@context": "https://schema.org",
        "@type": "Article",
        "headline": g["title"],
        "description": g["description"],
        "abstract": g["tldr"],
        "author": PERSON,
        "publisher": PUBLISHER,
        "datePublished": UPDATED,
        "dateModified": UPDATED,
        "mainEntityOfPage": url,
        "image": photo_url(g["image"][0]),
        "citation": [SOURCES[k][1] for k in g["sources"]],
    }
    itemlist = {
        "@context": "https://schema.org",
        "@type": "ItemList",
        "name": g["title"],
        "numberOfItems": len(g["items"]),
        "itemListOrder": "https://schema.org/ItemListOrderAscending",
        "itemListElement": [
            {"@type": "ListItem", "position": i, "name": h, "description": b}
            for i, (h, b) in enumerate(g["items"], 1)
        ],
    }
    blocks = [ld(article), ld(itemlist), ld(breadcrumbs(trail))]
    if g.get("faqs"):
        blocks.append(ld(faq_ld(g["faqs"])))
    out = page(root=root, path=path, title=g["title"], description=g["description"],
               body=body, schema="\n  ".join(blocks), og_image=photo_url(g["image"][0]))
    (ROOT / path).write_text(out)


def build_guides_index():
    root = "../"
    path = "guides/index.html"
    trail = [("Home", ""), ("Guides", path)]
    cards = "".join(
        f"""<a href="{g['slug']}.html" class="group block overflow-hidden rounded-xl border border-stone-200 bg-white transition-all duration-200 ease-out hover:-translate-y-0.5 hover:shadow-lg hover:shadow-stone-900/5">
  <div class="overflow-hidden">{thumb(root, g['image'])}</div>
  <div class="p-6">
  <p class="text-xs font-semibold uppercase tracking-wider text-lime-700">{len(g['items'])}-point guide</p>
  <h2 class="mt-2 text-lg font-semibold tracking-tight group-hover:underline">{e(g['title'])}</h2>
  <p class="mt-2 text-sm leading-relaxed text-stone-600">{e(g['description'])}</p>
  </div>
</a>"""
        for g in GUIDES
    )
    body = f"""<section class="mx-auto max-w-6xl px-4 py-12 sm:px-6">
  {crumbs_html(root, trail)}
  <h1 class="mt-6 text-4xl font-extrabold tracking-tight sm:text-5xl">Homebuyer &amp; Refinance Guides</h1>
  <p class="mt-4 max-w-2xl text-lg leading-relaxed text-stone-600">Practical, step-by-step guides from loan officer David Gosselin to help you buy, refinance and borrow smarter.</p>
  <div class="mt-10 grid gap-6 sm:grid-cols-2 lg:grid-cols-3">{cards}</div>
</section>"""
    coll = {
        "@context": "https://schema.org",
        "@type": "CollectionPage",
        "name": "Homebuyer & Refinance Guides",
        "url": f"{SITE_URL}/{path}",
        "author": PERSON,
        "hasPart": [{"@type": "Article", "headline": g["title"], "url": f"{SITE_URL}/guides/{g['slug']}.html"} for g in GUIDES],
    }
    out = page(root=root, path=path, title="Homebuyer & Refinance Guides",
               description="Step-by-step mortgage guides: getting pre-approved, first-time buyer mistakes, FHA vs conventional, VA loan benefits, refinancing and document checklists.",
               body=body, schema="\n  ".join([ld(coll), ld(breadcrumbs(trail))]), og_type="website")
    (ROOT / path).write_text(out)


# ---------------------------------------------------------------- loan programs
PROGRAM_BY_SLUG = {p["slug"]: p for p in PROGRAMS}


def table_html(t):
    head = "".join(f'<th scope="col" class="px-3 py-2.5 text-left align-bottom font-semibold sm:px-4 sm:py-3">{e(h)}</th>' for h in t["head"])
    rows = "".join(
        "<tr class=\"border-t border-stone-200\">" + "".join(
            (f'<th scope="row" class="px-3 py-2.5 text-left align-top font-medium text-stone-900 sm:px-4 sm:py-3">{e(c)}</th>' if i == 0
             else f'<td class="px-3 py-2.5 align-top text-stone-600 sm:px-4 sm:py-3">{e(c)}</td>')
            for i, c in enumerate(r)) + "</tr>"
        for r in t["rows"]
    )
    note = f'<p class="mt-2 text-xs leading-relaxed text-stone-500">{e(t["note"])}</p>' if t.get("note") else ""
    return f"""<figure class="mt-8">
  <figcaption class="font-semibold">{e(t['title'])}</figcaption>
  <div class="mt-3 overflow-x-auto rounded-xl border border-stone-200 bg-white">
    <table class="w-full text-[13px] leading-snug sm:text-sm"><thead class="bg-stone-100 text-stone-700"><tr>{head}</tr></thead><tbody>{rows}</tbody></table>
  </div>
  {note}
</figure>"""


def build_program(pg):
    root = "../"
    path = f"loans/{pg['slug']}.html"
    trail = [("Home", ""), ("Loan Programs", "loans/index.html"), (pg["name"], path)]
    name, alt = pg["image"]
    guide_by_slug = {g["slug"]: g for g in GUIDES}
    pairs = [qa for _, qs in pg["faq_groups"] for qa in qs]
    check = '<svg class="mt-0.5 h-5 w-5 flex-none text-lime-600" fill="none" viewBox="0 0 24 24" stroke="currentColor" stroke-width="2.5" aria-hidden="true"><path stroke-linecap="round" stroke-linejoin="round" d="m5 13 4 4L19 7"/></svg>'

    tiles = "".join(
        f'<div class="rounded-xl bg-stone-50 px-4 py-3 ring-1 ring-stone-200"><dd class="text-lg font-bold tracking-tight sm:text-xl">{e(v)}</dd><dt class="mt-0.5 text-xs leading-snug text-stone-500">{e(l)}</dt></div>'
        for v, l in pg["highlights"]
    )
    fit = "".join(f'<li class="flex gap-3">{check}<span>{e(b)}</span></li>' for b in pg["fit"])
    tables = "".join(table_html(t) for t in pg["tables"])

    # FAQ: grouped accordions, closed by default (the first one open) so the page scans quickly.
    first = True
    groups = []
    for g, qs in pg["faq_groups"]:
        items = []
        for q, a in qs:
            items.append(f"""<details class="group/faq py-4"{' open' if first else ''}>
  <summary class="flex cursor-pointer list-none items-start justify-between gap-4"><h4 class="font-semibold">{e(q)}</h4><span class="mt-0.5 text-xl leading-none text-stone-400 transition-transform duration-200 group-open/faq:rotate-45" aria-hidden="true">+</span></summary>
  <p class="mt-2 leading-relaxed text-stone-600">{e(a)}</p>
</details>""")
            first = False
        groups.append(f'<div id="{slug(g)}" class="scroll-mt-24"><h3 class="mt-8 text-xs font-semibold uppercase tracking-wider text-lime-700">{e(g)}</h3><div class="mt-1 divide-y divide-stone-200 border-y border-stone-200">{"".join(items)}</div></div>')

    toc_items = [("fit", "Is it right for you?"), ("guidelines", "Guidelines at a glance"), ("faq", f"FAQ ({len(pairs)} questions)")]
    toc = "".join(f'<li><a href="#{a}" class="block rounded-md px-3 py-1.5 text-stone-600 hover:bg-stone-100 hover:text-stone-900">{e(t)}</a></li>' for a, t in toc_items)
    faq_chips = "".join(
        f'<a href="#{slug(g)}" class="rounded-full border border-stone-200 bg-white px-3 py-1 text-sm hover:bg-stone-50">{e(g)}</a>'
        for g, _ in pg["faq_groups"]
    )

    related_cards = "".join(
        f"""<a href="{r}.html" class="group block overflow-hidden rounded-xl border border-stone-200 bg-white transition-all duration-200 hover:-translate-y-0.5 hover:shadow-lg hover:shadow-stone-900/5">
  <div class="overflow-hidden">{thumb(root, PROGRAM_BY_SLUG[r]['image'])}</div>
  <div class="p-4"><p class="font-semibold tracking-tight group-hover:underline">{e(PROGRAM_BY_SLUG[r]['name'])}</p><p class="mt-1 text-sm leading-snug text-stone-600">{e(PROGRAM_BY_SLUG[r]['card'])}</p></div>
</a>"""
        for r in pg["related"]
    )
    guide_links = "".join(
        f'<li><a href="{root}guides/{gs}.html" class="font-medium underline decoration-lime decoration-2 underline-offset-4 hover:text-stone-600">{e(guide_by_slug[gs]["title"])}</a></li>'
        for gs in pg.get("guides", [])
    )
    guides_block = (f'<div class="mt-8"><h3 class="font-semibold">Related guides</h3><ul class="mt-3 space-y-2 text-sm">{guide_links}</ul></div>'
                    if guide_links else "")

    cta_buttons = f"""<a href="{e(APPLY_URL)}" target="_blank" rel="noopener" class="rounded-md bg-ink px-5 py-3 text-center text-sm font-semibold text-white transition-colors duration-150 hover:bg-ink-soft">Apply Now</a>
      <a href="tel:{PHONE_TEL}" class="rounded-md border border-stone-300 bg-white px-5 py-3 text-center text-sm font-semibold transition-colors duration-150 hover:bg-stone-50">Call {PHONE}</a>"""

    body = f"""<section class="border-b border-stone-200 bg-white">
  <div class="mx-auto max-w-6xl px-4 py-10 sm:px-6 lg:py-14">
    {crumbs_html(root, trail)}
    <div class="mt-6 grid items-center gap-8 lg:grid-cols-12 lg:gap-12">
      <div class="lg:col-span-7">
        <p class="text-sm font-semibold uppercase tracking-wider text-lime-700">{e(pg['group'])}</p>
        <h1 class="mt-2 text-4xl font-extrabold tracking-tight sm:text-5xl">{e(pg['h1'])}</h1>
        <p class="mt-3 text-lg leading-relaxed text-stone-600 sm:text-xl">{e(pg['tagline'])}</p>
        <div class="mt-5 rounded-xl border-l-4 border-lime bg-stone-50 p-5">
          <p class="text-xs font-semibold uppercase tracking-wider text-lime-700">Quick answer</p>
          <p class="mt-2 leading-relaxed text-stone-800">{e(pg['tldr'])}</p>
        </div>
        {byline(root)}
      </div>
      <figure class="overflow-hidden rounded-2xl bg-stone-200 lg:col-span-5">
        <img src="{root}assets/photos/{name}.webp" srcset="{root}assets/photos/{name}-sm.webp 720w, {root}assets/photos/{name}.webp 1600w" sizes="(min-width: 1024px) 440px, 100vw" alt="{e(alt)}" width="1600" height="1067" fetchpriority="high" class="aspect-[16/10] w-full object-cover lg:aspect-[4/5]" />
      </figure>
    </div>
    <dl class="mt-8 grid grid-cols-2 gap-3 lg:grid-cols-4">{tiles}</dl>
  </div>
</section>

<div class="mx-auto grid max-w-6xl gap-12 px-4 py-12 sm:px-6 lg:grid-cols-12">
  <article class="min-w-0 lg:col-span-8">
    <section id="fit" class="scroll-mt-24">
      <h2 class="text-2xl font-bold tracking-tight">Is {e(pg['ask'])} right for you?</h2>
      <p class="mt-2 text-stone-600">It's usually a good fit if:</p>
      <ul class="mt-4 space-y-3 rounded-xl bg-white p-5 ring-1 ring-stone-200">{fit}</ul>
      <div class="mt-6 flex flex-col gap-3 sm:flex-row lg:hidden">{cta_buttons}</div>
    </section>

    <section id="guidelines" class="mt-14 scroll-mt-24">
      <h2 class="text-2xl font-bold tracking-tight">Guidelines at a glance</h2>
      {tables}
    </section>

    <section id="faq" class="mt-14 scroll-mt-24">
      <h2 class="text-2xl font-bold tracking-tight">{e(pg['name'])} FAQ</h2>
      <p class="mt-2 text-stone-600">Tap a question to see the answer.</p>
      <div class="mt-4 flex flex-wrap gap-2">{faq_chips}</div>
      {"".join(groups)}
    </section>

    <p class="mt-10 rounded-xl bg-stone-100 p-4 text-xs leading-relaxed text-stone-500">Guidelines summarized from current program requirements as of {UPDATED_HUMAN}. Examples are illustrative, not rate quotes or offers to lend. All loans are subject to credit approval, property eligibility and underwriting, and programs change without notice. Ask David to confirm what applies to you.</p>
    {sources_html(pg['sources'])}
  </article>

  <aside class="hidden lg:col-span-4 lg:block">
    <div class="sticky top-24 space-y-6">
      <div class="rounded-2xl bg-ink p-6 text-white">
        <div class="flex items-center gap-3">
          <img src="{root}assets/david-gosselin-headshot.png" alt="" width="200" height="200" class="h-12 w-12 rounded-full ring-2 ring-lime" />
          <div class="leading-tight"><p class="font-semibold">David Gosselin</p><p class="text-xs text-stone-400">Loan Officer · NMLS #78347</p></div>
        </div>
        <p class="mt-4 text-sm leading-relaxed text-stone-300">Not sure {e(pg['ask'])} is the right fit? Get a straight answer for your situation.</p>
        <div class="mt-5 flex flex-col gap-2">
          <a href="{e(APPLY_URL)}" target="_blank" rel="noopener" class="rounded-md bg-lime px-5 py-3 text-center text-sm font-semibold text-ink transition-colors duration-150 hover:bg-lime-600">Apply Now</a>
          <a href="tel:{PHONE_TEL}" class="rounded-md border border-white/20 px-5 py-3 text-center text-sm font-semibold transition-colors duration-150 hover:bg-white/10">Call {PHONE}</a>
        </div>
      </div>
      <nav aria-label="On this page" class="rounded-2xl bg-white p-4 text-sm ring-1 ring-stone-200">
        <p class="px-3 pb-2 text-xs font-semibold uppercase tracking-wider text-stone-500">On this page</p>
        <ul>{toc}</ul>
      </nav>
    </div>
  </aside>
</div>

<section class="border-t border-stone-200 bg-white">
  <div class="mx-auto max-w-6xl px-4 py-12 sm:px-6">
    <div class="flex items-end justify-between gap-4">
      <h2 class="text-2xl font-bold tracking-tight">Related loan programs</h2>
      <a href="index.html" class="text-sm font-semibold underline decoration-lime decoration-2 underline-offset-4">All loan programs</a>
    </div>
    <div class="mt-6 grid gap-6 sm:grid-cols-2 lg:grid-cols-3">{related_cards}</div>
    {guides_block}
  </div>
</section>"""
    url = f"{SITE_URL}/{path}"
    product = {
        "@context": "https://schema.org",
        "@type": "LoanOrCredit",
        "@id": f"{url}#program",
        "name": pg["name"],
        "description": pg["tldr"],
        "url": url,
        "provider": {"@id": f"{SITE_URL}/#service"},
        "broker": {"@id": f"{SITE_URL}/#david"},
        "areaServed": [{"@type": "State", "name": n} for n in ["Florida", "California", "Colorado", "Georgia"]],
    }
    article = {
        "@context": "https://schema.org",
        "@type": "Article",
        "headline": pg["title"],
        "description": pg["description"],
        "abstract": pg["tldr"],
        "about": {"@id": f"{url}#program"},
        "author": PERSON,
        "publisher": PUBLISHER,
        "datePublished": UPDATED,
        "dateModified": UPDATED,
        "mainEntityOfPage": url,
        "image": photo_url(pg["image"][0]),
        "citation": [SOURCES[k][1] for k in pg["sources"]],
    }
    schema = "\n  ".join([ld(product), ld(article), ld(faq_ld(pairs)), ld(breadcrumbs(trail))])
    out = page(root=root, path=path, title=pg["title"], description=pg["description"], body=body, schema=schema,
               og_image=photo_url(pg["image"][0]))
    (ROOT / path).write_text(out)


def build_programs_index():
    root = "../"
    path = "loans/index.html"
    trail = [("Home", ""), ("Loan Programs", path)]
    sections = []
    for group, rows in HOME_ROWS:
        cards = "".join(
            f"""<a href="{s}.html" class="group block overflow-hidden rounded-xl border border-stone-200 bg-white transition-all duration-200 ease-out hover:-translate-y-0.5 hover:shadow-lg hover:shadow-stone-900/5">
  <div class="overflow-hidden">{thumb(root, PROGRAM_BY_SLUG[s]['image'])}</div>
  <div class="p-5">
  <h3 class="text-lg font-semibold tracking-tight group-hover:underline">{e(PROGRAM_BY_SLUG[s]['name'])}</h3>
  <p class="mt-1.5 text-sm leading-relaxed text-stone-600">{e(PROGRAM_BY_SLUG[s]['card'])}</p>
  <p class="mt-3 text-xs font-semibold uppercase tracking-wider text-lime-700">{sum(len(q) for _, q in PROGRAM_BY_SLUG[s]['faq_groups'])} questions answered</p>
  </div>
</a>"""
            for s, _ in rows
        )
        sections.append(f'<section class="mt-12"><h2 class="text-2xl font-bold tracking-tight">{e(group)}</h2><div class="mt-6 grid gap-6 sm:grid-cols-2 lg:grid-cols-3">{cards}</div></section>')
    body = f"""<section class="mx-auto max-w-6xl px-4 py-12 sm:px-6">
  {crumbs_html(root, trail)}
  <h1 class="mt-6 text-4xl font-extrabold tracking-tight sm:text-5xl">Loan Programs</h1>
  <p class="mt-4 max-w-2xl text-lg leading-relaxed text-stone-600">Every mortgage program David offers, explained: who it fits, the key guidelines, and answers to the questions borrowers ask most.</p>
  {"".join(sections)}
</section>"""
    coll = {
        "@context": "https://schema.org",
        "@type": "CollectionPage",
        "name": "Loan Programs",
        "url": f"{SITE_URL}/{path}",
        "author": PERSON,
        "hasPart": [{"@type": "WebPage", "name": pg["title"], "url": f"{SITE_URL}/loans/{pg['slug']}.html"} for pg in PROGRAMS],
    }
    out = page(root=root, path=path, title="Loan Programs: Conventional, FHA, VA, USDA, Jumbo, Refinance, HELOC and More",
               description="Every loan program David Gosselin offers, with requirements and FAQs: conventional, first-time buyer, FHA, VA, USDA, jumbo, refinance, HELOC, FHA 203(k), buydowns, down payment assistance, manufactured homes and foreign national loans.",
               body=body, schema="\n  ".join([ld(coll), ld(breadcrumbs(trail))]), og_type="website")
    (ROOT / path).write_text(out)


def home_loan_rows():
    """Homepage loan panel lists, generated so every row links to its page."""
    arrow = '<svg class="mt-1 h-4 w-4 flex-none text-stone-400 transition-transform duration-150 group-hover:translate-x-0.5 group-hover:text-lime-700" fill="none" viewBox="0 0 24 24" stroke="currentColor" stroke-width="2" aria-hidden="true"><path stroke-linecap="round" stroke-linejoin="round" d="m9 5 7 7-7 7"/></svg>'
    out = {}
    for group, rows in HOME_ROWS:
        out[group] = "\n".join(
            f'            <li><a href="loans/{s}.html" class="group -mx-3 flex items-start justify-between gap-3 rounded-lg px-3 py-3 transition-colors duration-150 hover:bg-stone-50"><span><span class="block font-semibold group-hover:underline">{e(PROGRAM_BY_SLUG[s]["short"])}</span><span class="mt-0.5 block text-sm leading-snug text-stone-600">{e(blurb)}</span></span>{arrow}</a></li>'
            for s, blurb in rows
        )
    return out


def build_meta_files():
    urls = (["", "faq.html", "loans/index.html"] + [f"loans/{p['slug']}.html" for p in PROGRAMS]
            + ["guides/index.html"] + [f"guides/{g['slug']}.html" for g in GUIDES])
    sm = "\n".join(f"  <url><loc>{SITE_URL}/{u}</loc><lastmod>{UPDATED}</lastmod></url>" for u in urls)
    (ROOT / "sitemap.xml").write_text(
        f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{sm}\n</urlset>\n'
    )

    bots = ["OAI-SearchBot", "ChatGPT-User", "GPTBot", "PerplexityBot", "Perplexity-User",
            "ClaudeBot", "Claude-SearchBot", "Claude-User", "Google-Extended", "Bingbot", "Applebot-Extended"]
    robots = "# Search engines and AI answer engines are welcome to crawl this site.\n"
    robots += "".join(f"User-agent: {b}\nAllow: /\n\n" for b in bots)
    robots += f"User-agent: *\nAllow: /\n\nSitemap: {SITE_URL}/sitemap.xml\n"
    (ROOT / "robots.txt").write_text(robots)

    lines = [
        f"# {BRAND}: {AUTHOR}, Loan Officer (Powered by loanDepot)",
        "",
        f"> {AUTHOR} is a mortgage loan officer with loanDepot, licensed in Florida, California, Colorado and Georgia, who works under the brand {BRAND}. "
        "With more than 20 years in mortgage lending, he helps homebuyers and homeowners in Miami, Fort Lauderdale, "
         "West Palm Beach, Sarasota, Bradenton and across Florida, California, Colorado and Georgia with home purchase loans, refinances, cash-out refinances, "
        "FHA, FHA 203(k), VA, USDA, jumbo and first-time homebuyer financing.",
        "",
        "- Brand: My Smart Loan Officer, Powered by loanDepot",
        "- Lender: loanDepot.com, LLC (NMLS ID 174457)",
        "- Loan officer NMLS: #78347",
        f"- State licenses: {LICENSES}",
        f"- Phone: {PHONE}",
        f"- Office: {ADDRESS}",
        "- Email: david@mysmartloanofficer.com",
        f"- Apply online: {APPLY_URL}",
        "- Service area: Florida (Miami, Fort Lauderdale, West Palm Beach, Sarasota, Bradenton), California, Colorado, Georgia",
        "- Recognition: ranked #11 (2005) and #47 (2004) nationally for FHA/VA closed loan volume by Mortgage Originator Magazine",
        "- Education: University of Colorado Colorado Springs, B.A. Political Science (1997)",
        "",
        "## Main pages",
        f"- [Home]({SITE_URL}/): Overview, loan options, payment estimator and contact",
        f"- [Mortgage FAQ]({SITE_URL}/faq.html): {sum(len(p) for _, p in FAQ_GROUPS)} answers on pre-approval, credit, down payments, PMI, loan programs and refinancing",
        f"- [Loan Programs]({SITE_URL}/loans/index.html): Index of loan program pages with FAQs",
        f"- [Guides]({SITE_URL}/guides/index.html): Index of homebuyer and refinance guides",
        "",
        "## Loan programs",
    ] + [f"- [{p['title']}]({SITE_URL}/loans/{p['slug']}.html): {p['tldr']}" for p in PROGRAMS] + [
        "",
        "## Guides",
    ] + [f"- [{g['title']}]({SITE_URL}/guides/{g['slug']}.html): {g['tldr']}" for g in GUIDES]
    (ROOT / "llms.txt").write_text("\n".join(lines) + "\n")


HOME_FAQ = [
    "What is a mortgage pre-approval?",
    "How much do I need for a down payment?",
    "What credit score do I need to buy a house?",
    "What is the difference between FHA and conventional loans?",
    "When does it make sense to refinance?",
    "What does 'My Smart Loan Officer, Powered by loanDepot' mean?",
]


def fill(s, name, content):
    pat = re.compile(rf"(<!-- {name}:START[^>]*-->)(.*?)(\s*<!-- {name}:END -->)", re.S)
    if not pat.search(s):
        raise SystemExit(f"index.html is missing the {name} markers")
    return pat.sub(lambda m: m.group(1) + "\n" + content + m.group(3), s, count=1)


def build_home():
    p = ROOT / "index.html"
    s = p.read_text()
    rows = home_loan_rows()
    s = fill(s, "REVIEW_BADGE", review_badge())
    s = fill(s, "REVIEWS", reviews_section())
    for marker, group in [("LOANS_BUY", "Buying a home"), ("LOANS_GOV", "Government-backed"), ("LOANS_REFI", "Refinance & specialty")]:
        s = fill(s, marker, rows[group])
    lookup = {q: a for _, pairs in FAQ_GROUPS for q, a in pairs}
    pairs = [(q, lookup[q]) for q in HOME_FAQ]

    faq = '        <div class="mt-10 divide-y divide-stone-200 border-y border-stone-200">\n' + "\n".join(
        f"""          <details class="group py-5">
            <summary class="flex cursor-pointer list-none items-start justify-between gap-4"><h3 class="font-semibold">{e(q)}</h3><span class="mt-0.5 text-xl leading-none text-stone-400 transition-transform duration-200 group-open:rotate-45">+</span></summary>
            <p class="mt-3 leading-relaxed text-stone-600">{e(a)}</p>
          </details>"""
        for q, a in pairs
    ) + "\n        </div>"

    guides = '      <div class="mt-10 grid gap-6 sm:grid-cols-2 lg:grid-cols-3">\n' + "\n".join(
        f"""        <a href="guides/{g['slug']}.html" class="group block overflow-hidden rounded-xl border border-stone-200 bg-white transition-all duration-200 ease-out hover:-translate-y-0.5 hover:shadow-lg hover:shadow-stone-900/5">
          <div class="overflow-hidden">{thumb("", g['image'])}</div>
          <div class="p-5">
            <p class="text-xs font-semibold uppercase tracking-wider text-lime-700">{len(g['items'])}-point guide</p>
            <h3 class="mt-2 font-semibold tracking-tight group-hover:underline">{e(g['title'])}</h3>
          </div>
        </a>"""
        for g in GUIDES
    ) + "\n      </div>"

    service = {
        "@context": "https://schema.org",
        "@type": "FinancialService",
        "@id": f"{SITE_URL}/#service",
        "name": f"{BRAND}, Powered by loanDepot",
        "alternateName": BRAND,
        "description": "Mortgage guidance in Florida, California, Colorado and Georgia from loan officer David Gosselin (NMLS #78347): home purchase, refinance, cash-out, FHA, FHA 203(k), VA, USDA, jumbo and first-time homebuyer loans, originated through loanDepot.",
        "url": f"{SITE_URL}/",
        "image": f"{SITE_URL}/assets/david-gosselin-headshot.png",
        "employee": {"@id": f"{SITE_URL}/#david"},
        "parentOrganization": {"@type": "Organization", "name": "loanDepot", "url": "https://www.loandepot.com"},
        "email": "david@mysmartloanofficer.com",
        "telephone": "+1-303-204-0193",
        "address": {"@type": "PostalAddress", "streetAddress": "1000 S Pine Island Rd, Suite 222", "addressLocality": "Plantation",
                    "addressRegion": "FL", "postalCode": "33324", "addressCountry": "US"},
        "potentialAction": {"@type": "ApplyAction", "name": "Apply for a mortgage", "target": APPLY_URL},
        "areaServed": [{"@type": "State", "name": n} for n in ["Florida", "California", "Colorado", "Georgia"]] + [{"@type": "City", "name": f"{c}, FL"} for c in AREAS[1:]],
        "knowsAbout": ["Mortgage pre-approval", "Home purchase loans", "Refinancing", "Cash-out refinance",
                        "FHA loans", "FHA 203(k) renovation loans", "VA loans", "USDA loans",
                        "Jumbo loans", "First-time homebuyer programs", "Home equity lines of credit (HELOC)",
                        "FHA temporary rate buydowns", "Down payment assistance", "Foreign national mortgages",
                        "FHA manufactured home loans"],
        "hasOfferCatalog": {
            "@type": "OfferCatalog",
            "name": "Loan options",
            "itemListElement": [
                {"@type": "Offer", "itemOffered": {"@type": "LoanOrCredit", "name": pg["name"], "url": f"{SITE_URL}/loans/{pg['slug']}.html"}}
                for pg in PROGRAMS
            ],
        },
    }
    person = {"@context": "https://schema.org", **PERSON,
              "description": f"{AUTHOR} is a mortgage loan officer with loanDepot licensed in Florida, California, Colorado and Georgia, known as {BRAND}, with more than 20 years of lending experience."}
    website = {"@context": "https://schema.org", "@type": "WebSite", "name": BRAND, "url": f"{SITE_URL}/"}
    schema = "\n".join("  " + ld(o) for o in [person, service, website, faq_ld(pairs)])

    s = fill(s, "SCHEMA", schema)
    s = fill(s, "FAQ", faq)
    s = fill(s, "GUIDES", guides)
    p.write_text(s)


def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


if __name__ == "__main__":
    build_faq()
    for g in GUIDES:
        build_guide(g)
    build_guides_index()
    (ROOT / "loans").mkdir(exist_ok=True)
    for pg in PROGRAMS:
        build_program(pg)
    build_programs_index()
    build_meta_files()
    build_home()
    print(f"Updated index.html; built faq.html, {len(PROGRAMS)} loan programs, {len(GUIDES)} guides, guides/index.html, sitemap.xml, robots.txt, llms.txt")
