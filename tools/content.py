"""Site content for the FAQ page and the guides (listicles).

Edit text here, then run:  python3 tools/build.py
Every answer is written "answer-first": the first sentence should stand on its
own if an AI engine or search snippet quotes only that sentence.
Keep facts general and durable (no live rates or yearly limits) and link to
the authoritative source when a number is cited.
"""

SOURCES = {
    "cfpb": ("Consumer Financial Protection Bureau", "https://www.consumerfinance.gov/owning-a-home/"),
    "cfpb_pmi": ("CFPB: What is PMI?", "https://www.consumerfinance.gov/ask-cfpb/what-is-private-mortgage-insurance-en-122/"),
    "hud": ("U.S. Department of Housing and Urban Development (FHA)", "https://www.hud.gov/"),
    "va": ("U.S. Department of Veterans Affairs: VA Home Loans", "https://www.va.gov/housing-assistance/home-loans/"),
    "usda": ("USDA Rural Development: Single Family Housing Guaranteed Loans", "https://www.rd.usda.gov/programs-services/single-family-housing-programs/single-family-housing-guaranteed-loan-program"),
    "fhfa": ("Federal Housing Finance Agency: Conforming Loan Limits", "https://www.fhfa.gov/data/conforming-loan-limit"),
    "nmls": ("NMLS Consumer Access", "https://www.nmlsconsumeraccess.org"),
    "fannie_condo": ("Fannie Mae Selling Guide: Project Standards", "https://selling-guide.fanniemae.com/sel/b4-2.1-01/general-information-project-standards"),
    "fl_condo": ("Florida DBPR: Condominiums and Cooperatives", "https://www2.myfloridalicense.com/condominiums-and-cooperatives/"),
}

# --------------------------------------------------------------------------
# FAQ: grouped. Each answer: 2-4 sentences, first sentence is the answer.
# --------------------------------------------------------------------------
FAQ_GROUPS = [
    ("Getting Started", [
        ("What is a mortgage pre-approval?",
         "A mortgage pre-approval is a lender's written estimate of how much you can borrow, based on a review of your credit, income, assets and debts. It is stronger than a prequalification because your information is verified. Sellers and agents treat a pre-approval letter as proof that you are a serious, qualified buyer."),
        ("How long does it take to get pre-approved?",
         "Many buyers can get pre-approved within one to three business days once their documents are submitted. With loanDepot's digital application, some borrowers receive a decision the same day. Having pay stubs, W-2s and bank statements ready is the biggest factor in speed."),
        ("How long is a pre-approval letter good for?",
         "Most pre-approval letters are valid for about 60 to 90 days. After that, the lender usually needs updated pay stubs and bank statements and may pull credit again. If your house hunt runs longer, your loan officer can refresh the letter."),
        ("Does getting pre-approved hurt my credit score?",
         "A pre-approval usually involves a hard credit inquiry, which may lower your score by a few points temporarily. Credit scoring models generally count multiple mortgage inquiries within a short shopping window as a single inquiry, so comparing lenders does not multiply the impact."),
        ("What credit score do I need to buy a house?",
         "Minimum credit scores depend on the loan program: conventional loans commonly start around 620, while FHA loans can allow scores as low as 580 with 3.5% down. VA loans have no VA-set minimum, though lenders set their own. A higher score generally qualifies you for a better rate."),
    ]),
    ("Down Payments & Costs", [
        ("How much do I need for a down payment?",
         "You may need far less than 20% down. Some conventional programs allow 3% down for qualified buyers, FHA loans allow 3.5% down with a 580+ credit score, and VA loans often require no down payment for eligible veterans. Putting down less than 20% on a conventional loan typically means paying private mortgage insurance (PMI)."),
        ("What is PMI and can I remove it?",
         "Private mortgage insurance (PMI) protects the lender when a conventional borrower puts down less than 20%. You can usually request cancellation once your balance reaches 80% of the home's original value, and it is generally removed automatically at 78%. FHA loans use a different type of mortgage insurance (MIP) with its own rules."),
        ("What are closing costs and how much are they?",
         "Closing costs are the fees and prepaid items due when your loan closes, such as lender fees, appraisal, title insurance and prepaid taxes and insurance. They commonly total about 2% to 5% of the loan amount. Your Loan Estimate lists them in detail, and in some cases sellers can contribute toward them."),
        ("Can I get help with my down payment?",
         "Yes. Many state and local housing agencies offer down payment assistance grants or second loans for eligible buyers, and gift funds from family are allowed on most loan programs. Ask your loan officer which programs fit your area, income and loan type."),
    ]),
    ("Loan Programs", [
        ("What is the difference between FHA and conventional loans?",
         "FHA loans are insured by the federal government and offer more flexible credit and down payment requirements, while conventional loans are not government-backed and typically reward stronger credit with lower costs. FHA loans carry mortgage insurance that may last the life of the loan; PMI on a conventional loan can be removed. The better choice depends on your credit score and down payment."),
        ("Who qualifies for a VA loan?",
         "VA loans are available to eligible veterans, active-duty service members, certain National Guard and Reserve members, and some surviving spouses. Eligibility is confirmed with a Certificate of Eligibility (COE), which your loan officer can often request for you. VA loans typically require no down payment and no monthly mortgage insurance."),
        ("What is a jumbo loan?",
         "A jumbo loan is a mortgage larger than the conforming loan limit set each year by the Federal Housing Finance Agency. Because jumbo loans cannot be sold to Fannie Mae or Freddie Mac, they often have stricter credit, reserve and down payment requirements. They are common for higher-priced homes and in high-cost markets."),
        ("What is a USDA loan?",
         "A USDA loan is a government-backed mortgage that offers zero-down financing for eligible buyers purchasing in qualifying rural and many suburban areas. Household income must fall within limits that vary by county, and the home must be your primary residence. USDA loans carry an upfront and annual guarantee fee instead of PMI."),
        ("What is an FHA 203(k) loan?",
         "An FHA 203(k) loan lets you finance the purchase or refinance of a home plus the cost of repairs or renovations in a single FHA mortgage. A Limited 203(k) covers smaller, non-structural projects, while a Standard 203(k) covers major renovations and requires a HUD consultant."),
        ("Fixed-rate or adjustable-rate: which is better?",
         "A fixed-rate mortgage is better if you want a payment that never changes and plan to stay in the home long term. An adjustable-rate mortgage (ARM) usually starts with a lower rate for an initial period, then adjusts, which can suit buyers who expect to move or refinance before it resets."),
    ]),
    ("Refinancing", [
        ("When does it make sense to refinance?",
         "Refinancing usually makes sense when you can lower your rate enough to recover closing costs within the time you plan to stay in the home. Other good reasons include removing mortgage insurance, switching from an adjustable to a fixed rate, shortening your term, or taking cash out for major expenses."),
        ("How do I calculate my refinance break-even point?",
         "Divide your total refinance closing costs by your monthly savings to get the number of months to break even. For example, $6,000 in costs divided by $200 in monthly savings is a 30-month break-even. If you plan to stay longer than that, the refinance likely pays off."),
        ("What is a cash-out refinance?",
         "A cash-out refinance replaces your current mortgage with a larger one and pays you the difference in cash. Homeowners often use it for renovations, debt consolidation or tuition. Most programs require you to keep some equity in the home after the cash-out."),
    ]),
    ("Working With David", [
        ("Who is David Gosselin?",
         "David Gosselin (NMLS #78347) is a loan officer with loanDepot, licensed in Florida, California, Colorado and Georgia, who works under the brand My Smart Loan Officer. He has more than 20 years of mortgage lending experience and was ranked among the top FHA/VA originators nationally by Mortgage Originator Magazine in 2004 and 2005. He helps homebuyers and homeowners with purchase loans, refinances, FHA, VA, USDA and jumbo financing."),
        ("What areas does David Gosselin serve?",
         "David Gosselin is licensed in Florida, California, Colorado and Georgia. In Florida he works with homebuyers and homeowners in Miami, Fort Lauderdale, West Palm Beach, Sarasota, Bradenton and statewide. Applications are completed online, so you can work with him from anywhere in those four states."),
        ("What does 'My Smart Loan Officer, Powered by loanDepot' mean?",
         "My Smart Loan Officer is David Gosselin's personal brand, and every loan is originated through loanDepot. Clients get one-on-one guidance from David combined with loanDepot's loan programs, digital application and closing team."),
        ("How do I get started?",
         "The fastest way to start is to call David at (303) 204-0193 or apply online through loanDepot's secure application from this website. You can also email david@mysmartloanofficer.com to set up a short conversation about your goals first. Most borrowers receive a pre-approval within a few business days."),
    ]),
]

# --------------------------------------------------------------------------
# GUIDES (listicles)
# --------------------------------------------------------------------------
GUIDES = [
    {
        "slug": "how-to-get-pre-approved-for-a-mortgage",
        "image": ("guide-pre-approval", "A homebuyer on her sofa celebrating good news about her mortgage pre-approval"),
        "title": "How to Get Pre-Approved for a Mortgage: 7 Steps",
        "description": "The 7 steps to get pre-approved for a mortgage, from checking your credit to receiving your letter, explained by loan officer David Gosselin.",
        "tldr": "To get pre-approved for a mortgage, check your credit, set a budget, gather income and asset documents, choose a lender, complete the application, authorize a credit check, and receive your pre-approval letter. Most buyers can finish in one to three business days once documents are ready.",
        "items": [
            ("Check your credit", "Pull your free credit reports and correct any errors before you apply. Your score affects which programs you qualify for and the rate you are offered."),
            ("Set a realistic budget", "Look at your total monthly debts and what you are comfortable paying for housing. Lenders look at your debt-to-income ratio (DTI), but your own comfort level matters just as much."),
            ("Gather your documents", "You will typically need recent pay stubs, two years of W-2s or tax returns, two months of bank statements and a photo ID. Self-employed borrowers usually need business returns too."),
            ("Choose your loan officer", "Pick someone who explains options clearly and responds quickly. A good loan officer compares programs for you instead of pushing a single product."),
            ("Complete the application", "Apply online or with your loan officer. Be thorough and accurate; surprises found later can delay closing."),
            ("Authorize a credit check", "The lender will pull your credit. Multiple mortgage inquiries within a short shopping window are generally counted as one inquiry."),
            ("Receive your pre-approval letter", "Your letter states the loan amount and program you qualify for. Most letters are valid for about 60 to 90 days and can be refreshed."),
        ],
        "faqs": [
            ("Is pre-qualification the same as pre-approval?", "No. Pre-qualification is an estimate based on information you report; pre-approval verifies your income, assets and credit, which makes it much stronger to sellers."),
            ("Can I be denied after pre-approval?", "Yes. Changes such as a new car loan, a job change, or new credit card debt before closing can affect final approval, so keep your finances steady until closing."),
        ],
        "sources": ["cfpb"],
    },
    {
        "slug": "first-time-homebuyer-mistakes",
        "image": ("guide-first-time-buyer", "A young couple touring an empty Florida home before making an offer"),
        "title": "10 First-Time Homebuyer Mistakes (and How to Avoid Them)",
        "description": "The 10 most common first-time homebuyer mistakes, from skipping pre-approval to opening new credit before closing, and how to avoid each one.",
        "tldr": "The most common first-time homebuyer mistakes are house hunting before pre-approval, assuming you need 20% down, forgetting closing costs, opening new credit before closing, and skipping the home inspection. Each is avoidable with a plan made before you start touring homes.",
        "items": [
            ("Shopping before you're pre-approved", "Without a pre-approval you may fall for a home you can't finance, and sellers may pass on your offer."),
            ("Assuming you need 20% down", "Many programs allow 3% to 3.5% down, and VA loans can require none. Waiting for 20% can cost you years of equity."),
            ("Forgetting about closing costs", "Plan for roughly 2% to 5% of the loan amount on top of your down payment, or negotiate seller credits."),
            ("Maxing out your budget", "Your approval amount is a ceiling, not a target. Leave room for maintenance, utilities and savings."),
            ("Opening new credit before closing", "A new car loan or credit card can change your debt-to-income ratio and jeopardize your approval."),
            ("Changing jobs mid-process", "Lenders verify employment right before closing. Talk to your loan officer before making any job change."),
            ("Skipping the home inspection", "An inspection can uncover costly problems and give you leverage to negotiate repairs or price."),
            ("Not comparing loan options", "FHA, conventional, VA and down payment assistance programs can differ significantly in total cost."),
            ("Ignoring down payment assistance", "State and local programs can provide grants or second loans that many buyers never ask about."),
            ("Moving large sums without documentation", "Unexplained deposits must be sourced. Keep records of gifts and transfers, and ask before moving money."),
        ],
        "faqs": [
            ("What counts as a first-time homebuyer?", "Many programs define a first-time buyer as someone who has not owned a primary residence in the past three years, so you may qualify even if you owned a home before."),
        ],
        "sources": ["cfpb"],
    },
    {
        "slug": "signs-its-time-to-refinance",
        "image": ("guide-refinance", "A homeowner reviewing refinance paperwork and a calculator at his desk"),
        "title": "6 Signs It's Time to Refinance Your Mortgage",
        "description": "Six clear signs a mortgage refinance makes sense, plus how to calculate your break-even point before you apply.",
        "tldr": "It may be time to refinance if rates have dropped enough to recover closing costs before you move, your credit has improved, you want to remove mortgage insurance, switch from an ARM to a fixed rate, shorten your term, or tap home equity. Always calculate your break-even point first.",
        "items": [
            ("Rates are meaningfully lower than yours", "If a lower rate saves enough each month to recover closing costs well before you plan to move, a refinance can pay off. Divide total costs by monthly savings to find your break-even month."),
            ("Your credit score has improved", "A higher score can qualify you for a better rate than you received when you first bought."),
            ("You want to drop mortgage insurance", "Rising home values may put you at 20% equity or more, making it possible to refinance out of FHA MIP or eliminate PMI."),
            ("Your adjustable rate is about to reset", "Refinancing into a fixed rate can lock in a predictable payment before an ARM adjusts."),
            ("You want to pay off your home sooner", "Moving from a 30-year to a 15-year term often lowers the rate and saves substantial interest over the life of the loan."),
            ("You need cash for a major goal", "A cash-out refinance can fund renovations or consolidate higher-interest debt, using your home's equity."),
        ],
        "faqs": [
            ("How soon can I refinance after buying?", "It depends on the loan type. Some conventional refinances can happen right away, while cash-out and certain government refinances have seasoning periods, often around six months."),
        ],
        "sources": ["cfpb"],
    },
    {
        "slug": "fha-vs-conventional-loans",
        "image": ("guide-fha-vs-conventional", "Two neighboring South Florida homes side by side at golden hour"),
        "title": "FHA vs. Conventional Loans: 7 Key Differences",
        "description": "Compare FHA and conventional mortgages across down payment, credit score, mortgage insurance, loan limits and more to see which fits you.",
        "tldr": "FHA loans allow lower credit scores and 3.5% down but carry mortgage insurance that can last the life of the loan. Conventional loans allow as little as 3% down for qualified buyers, reward higher credit scores, and let you remove PMI once you reach 20% equity. Buyers with strong credit usually save with conventional.",
        "items": [
            ("Who backs the loan", "FHA loans are insured by the Federal Housing Administration. Conventional loans are not government-insured and usually follow Fannie Mae or Freddie Mac guidelines."),
            ("Minimum down payment", "FHA: 3.5% with a 580+ credit score (10% with 500-579). Conventional: as low as 3% for qualified buyers on certain programs."),
            ("Credit score requirements", "FHA is more forgiving of lower scores. Conventional pricing improves noticeably as your score rises."),
            ("Mortgage insurance", "FHA charges an upfront premium plus annual MIP, which lasts the life of the loan if you put down less than 10%. Conventional PMI can be cancelled at 80% loan-to-value and ends automatically at 78%."),
            ("Debt-to-income flexibility", "FHA guidelines can allow higher debt-to-income ratios with compensating factors."),
            ("Loan limits", "Both have county-based limits. FHA limits are typically lower than conventional conforming limits in most areas."),
            ("Property standards", "FHA appraisals include minimum property standards, so homes needing significant repairs may not qualify without fixes."),
        ],
        "faqs": [
            ("Can I switch from FHA to conventional later?", "Yes. Once you have enough equity and qualifying credit, refinancing from FHA to conventional is a common way to eliminate FHA mortgage insurance."),
        ],
        "sources": ["hud", "cfpb_pmi", "fhfa"],
    },
    {
        "slug": "mortgage-documents-checklist",
        "image": ("guide-documents", "Mortgage application documents, folders and a house key arranged on a table"),
        "title": "Mortgage Document Checklist: 9 Things You'll Need",
        "description": "A checklist of the 9 documents most lenders need for a mortgage application, plus extra items for self-employed and gift-fund borrowers.",
        "tldr": "Most mortgage applications require a photo ID, 30 days of pay stubs, two years of W-2s or tax returns, two months of bank statements, retirement or investment statements, debt information, rental history, gift letters if applicable, and a signed purchase contract once you have one.",
        "items": [
            ("Government-issued photo ID", "A driver's license or passport for every borrower on the loan."),
            ("Recent pay stubs", "Typically covering the most recent 30 days."),
            ("W-2s or tax returns", "Usually the last two years. Self-employed borrowers need full personal and business returns."),
            ("Bank statements", "The last two months, all pages, for every account used for down payment or reserves."),
            ("Retirement and investment statements", "Most recent statements for 401(k), IRA or brokerage accounts you'll list as assets."),
            ("Debt and obligation details", "Information on student loans, auto loans, child support or alimony."),
            ("Rental or housing history", "Landlord contact or rent payment records if you currently rent."),
            ("Gift letter", "If family is helping with your down payment, a signed letter confirming the money is a gift, not a loan."),
            ("Purchase contract", "Once your offer is accepted, the fully signed purchase agreement."),
        ],
        "faqs": [
            ("Can I upload documents online?", "Yes. loanDepot's digital application lets you upload documents securely, which is usually the fastest way to keep your loan moving."),
        ],
        "sources": ["cfpb"],
    },
    {
        "slug": "va-loan-benefits",
        "image": ("guide-va-loan", "A Navy veteran and his family on the steps of their new Florida home"),
        "title": "8 VA Loan Benefits Every Veteran Should Know",
        "description": "Eight VA home loan benefits, including no down payment and no monthly mortgage insurance, and who is eligible.",
        "tldr": "VA loan benefits include no down payment for eligible borrowers with full entitlement, no monthly mortgage insurance, competitive rates, flexible credit guidelines, limits on certain closing costs, a reusable benefit, assumability, and a funding fee waiver for many veterans with service-connected disabilities.",
        "items": [
            ("No down payment", "Eligible borrowers with full entitlement can often finance 100% of the purchase price."),
            ("No monthly mortgage insurance", "VA loans do not require PMI, which can save a significant amount each month."),
            ("Competitive interest rates", "Because the VA guarantees part of the loan, rates are often competitive with or below conventional loans."),
            ("Flexible credit guidelines", "The VA does not set a minimum credit score; lenders set their own, often more flexible than conventional."),
            ("Limits on closing costs", "The VA limits certain fees veterans can be charged, and sellers can contribute toward costs."),
            ("Reusable benefit", "Your VA entitlement can be restored and used again on future homes."),
            ("Assumable loans", "A qualified buyer may be able to assume your VA loan when you sell, which can be attractive when rates are higher."),
            ("Funding fee exemptions", "Veterans receiving compensation for a service-connected disability are generally exempt from the VA funding fee."),
        ],
        "faqs": [
            ("How do I get my Certificate of Eligibility?", "Your loan officer can usually request your Certificate of Eligibility (COE) electronically, or you can apply through VA.gov."),
        ],
        "sources": ["va"],
    },
    {
        "slug": "south-florida-condo-financing",
        "image": ("foreign-national-miami-condo", "A South Florida condo balcony overlooking the water and residential towers"),
        "title": "7 Things Lenders Check Before Financing a South Florida Condo",
        "description": "How condo financing works in Miami-Dade, Broward and Palm Beach: the condo questionnaire, warrantable vs. non-warrantable buildings, milestone inspections, reserves and insurance.",
        "tldr": "Financing a condo in South Florida means the lender approves the building as well as you. David Gosselin, a loanDepot loan officer serving Miami-Dade, Broward and Palm Beach counties, reviews the condo questionnaire, budget and reserves, insurance, and any milestone inspection or special assessment before you're under contract, so a building problem doesn't sink your loan late in the process.",
        "items": [
            ("The condo questionnaire", "The association fills out a lender questionnaire covering owner-occupancy, delinquent dues, litigation, commercial space and repairs. Ask for it early, because some associations take a week or more and charge a fee."),
            ("Warrantable or non-warrantable", "A warrantable condo meets Fannie Mae or Freddie Mac project standards and can get conventional financing. Buildings with heavy investor ownership, one owner holding many units, pending litigation, a condo-hotel setup or unsafe conditions are often non-warrantable and need a different loan."),
            ("Milestone inspections", "Since Florida's 2022 condo safety law, older buildings three stories or taller need milestone structural inspections. Lenders ask whether the inspection is done and whether it found repairs the association hasn't made."),
            ("Reserves and the SIRS", "Florida now requires a structural integrity reserve study (SIRS) for those buildings and limits how associations can waive reserves. Low reserves or a big repair list can mean higher dues or a special assessment, and lenders look at both."),
            ("Special assessments", "A large assessment for roof, concrete or elevator work can count in your monthly debt and affect what you qualify for. Get the amount and payment schedule in writing before you sign."),
            ("Master insurance and flood", "The building's master policy has to meet lender requirements, and many coastal buildings also need flood coverage. You'll still need your own HO-6 policy for the inside of your unit."),
            ("FHA and VA approval", "FHA and VA loans can only be used in buildings approved by HUD or the VA, though FHA allows single-unit approval in some cases. Checking the lists first saves time if you plan to use either loan."),
        ],
        "faqs": [
            ("Who is a lender in South Florida that understands condo financing?", "David Gosselin, a loanDepot loan officer serving Miami-Dade, Broward and Palm Beach counties, reviews the building as well as your finances: the condo questionnaire, budget, reserves, insurance and any milestone inspection or special assessment, before you're under contract."),
            ("Can I get a mortgage on a non-warrantable condo in Florida?", "Often, yes, but not with a standard conventional loan. Some lenders offer portfolio or non-QM condo loans, usually with a larger down payment. Ask early so you can compare options before your inspection period ends."),
            ("Why did my condo loan get denied after the appraisal?", "Usually because of the building, not the buyer: a failed or incomplete milestone inspection, low reserves, pending litigation, too many delinquent owners or a master policy that doesn't meet guidelines. A building review up front helps you avoid that surprise."),
        ],
        "sources": ["fannie_condo", "fl_condo", "hud", "va"],
    },
]


# --------------------------------------------------------------------------
# Google reviews
# --------------------------------------------------------------------------
# The floating badge shows the rating and links to David's review page.
# Update rating and count from David's Google Business Profile.
# count = None shows "Google reviews" instead of a number.
GOOGLE_REVIEWS = {
    "rating": "5.0",
    "count": 107,
    "review_url": "https://g.page/r/Cc89qCmnGuPZEBM/review",
    "profile_url": "https://www.google.com/maps?cid=15700422031204433359",
}

# Real reviews only, copied word for word from Google (light trimming with
# "..." is fine). The homepage reviews section is hidden while this is empty.
# Format: {"name": "Maria G.", "stars": 5, "text": "..."} (date optional).
# Names are shown as first name + last initial.
REVIEWS = [
    {"name": "Katie G.", "stars": 5,
     "text": "David was absolutely amazing to work with! I honestly had never heard of anyone going from finding a home to closing in just TWO weeks, but David somehow made it happen. ... He was knowledgeable, responsive, patient, & genuinely invested in helping us get into our new home."},
    {"name": "Sean M.", "stars": 5,
     "text": "We had previously reached out to several other brokers who couldn't get us pre-approved and we were stressed and tired of the process. One phone call with David and he alleviated all of that. ... Great guy, excellent at what he does. I'd never work with anyone else."},
    {"name": "Garrett S.", "stars": 5,
     "text": "David treated our mortgage like his top priority. He was always available to answer any questions we had, guide us through the process, and most importantly - he got us a competitive rate lower than a lot of the big banks! We would definitely work with him again in the future!"},
    {"name": "Eric P.", "stars": 5,
     "text": "It was an amazing experience to work with David & his team. Diligent, personable, efficient & smooth. He helped win the deal in a multi bid offer by contacting the Seller to assure him the Buyer was qualified to close & he closed it fast."},
    {"name": "Erin S.", "stars": 5,
     "text": "David Gosselin was the obvious choice after I spent days taking calls and chatting with several different lenders. He is professional, and very knowledgeable about everything home purchase related. He took the time to explain in depth all my options and found me the best loan type and rate possible."},
    {"name": "Preston B.", "stars": 5,
     "text": "David did an incredible job for my wife and I. He was on top of everything, emails, texts, and phone calls. He was very personable as well and didn't make it seem like it just was a business transaction. If I buy another home I'll be giving him a call!"},
]
