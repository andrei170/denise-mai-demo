"""Generate 8 neighborhood pillar pages from template + data."""
import os

NEIGHBORHOODS = [
    {
        "slug": "vancouver-realtor",
        "name": "Vancouver",
        "title_h1_em": "Top 1% Vancouver Realtor",
        "tagline": "Twenty-one neighbourhoods. One realtor team that knows the difference between Yaletown and Mount Pleasant.",
        "intro": "Vancouver real estate is not one market. It is twenty-one markets stacked on top of each other. The block sells different on East Hastings vs East Pender. The condo on Robson trades different than the condo on Granville. The Mai Real Estate Group has been listing and selling across all twenty-one Vancouver neighbourhoods for over twelve years.",
        "subareas": ["Yaletown", "Kitsilano", "Point Grey", "Downtown", "West End", "Mount Pleasant", "Main Street", "Commercial Drive", "Kerrisdale", "Dunbar"],
        "benchmarks": [("Detached", "~$1.95M", "East Van: $1.7M-$2.5M · West Side: $3M+"), ("Townhome", "~$1.05M", "East Van: $850K-$1.2M · West Side: $1.4M+"), ("Condo (1BR)", "~$650K", "Downtown: $700K · Mt Pleasant: $620K"), ("Condo (2BR)", "~$885K", "Yaletown: $1.0M · Kitsilano: $950K")],
        "moats": [("Twelve years of Vancouver-specific transactions", "Denise has personally closed deals across all twenty-one Vancouver neighbourhoods. The pricing intelligence is sub-block."), ("Vancouver-born and -raised", "Denise grew up in Vancouver. She knows which schools draw premium, which streets flood, and which buildings have history."), ("West Side luxury experience", "The Mai Group has closed multiple West Side detached transactions in the $3M-$8M range. Custom listing video produced for every one.")],
        "faqs": [("What is the average Vancouver home price in 2026?", "Greater Vancouver benchmark is approximately $1.95M for detached, $1.05M for townhomes, $785K for condos. Vancouver-proper averages run higher: West Side detached averages above $3M, while East Van runs $1.7M-$2.5M. Specific block-level pricing varies by zoning, lot size, and neighborhood character."), ("What is the best Vancouver neighborhood to buy in?", "Depends on your goals. Yaletown for downtown lifestyle, Kitsilano for beach + family, Point Grey for top schools, Mount Pleasant for emerging value, Commercial Drive for character. The Mai Group maps neighborhoods to your specific situation in our buyer consultation."), ("Should I buy on the West Side or East Side of Vancouver?", "West Side trades at a premium for school quality, lot sizes, and prestige. East Side trades for emerging-area appreciation and accessibility. Most first-time-buyer-with-family clients we work with start East Side and move West Side by their second purchase as equity grows.")],
    },
    {
        "slug": "burnaby-realtor",
        "name": "Burnaby",
        "title_h1_em": "Burnaby Realtor",
        "tagline": "Denise lives in Burnaby. The Mai Group knows Brentwood, Metrotown, and Buckingham like home.",
        "intro": "Burnaby is the second-largest city in British Columbia and the city where Denise Mai resides with her family. The Mai Real Estate Group has handled Burnaby buyer and seller transactions across Brentwood, Metrotown, Buckingham, Capitol Hill, Sullivan Heights, Lougheed, and Sperling for over a decade.",
        "subareas": ["Brentwood", "Metrotown", "Buckingham", "Capitol Hill", "Sullivan Heights", "Lougheed", "Sperling", "Vancouver Heights"],
        "benchmarks": [("Detached", "~$1.7M-$2.4M", "Capitol Hill premium · Brentwood mid · Metrotown variable"), ("Townhome", "~$1.05M", "$850K-$1.4M depending on neighborhood"), ("Condo (1BR)", "~$620K", "Brentwood high-rise: $650K-$750K"), ("Condo (2BR)", "~$820K", "Brentwood / Metrotown 2BR: $850K-$1.1M")],
        "moats": [("Denise's home city", "She lives in Burnaby. Denise's kids go to school here. The local-market knowledge is firsthand, not researched."), ("Brentwood + Metrotown SkyTrain expertise", "The Brentwood and Metrotown densification has reshaped Burnaby pricing in the last 8 years. Mai Group has tracked the entire transition transaction-by-transaction."), ("Capitol Hill detached specialty", "Capitol Hill's view-corridor premium is one of the most volatile in the Lower Mainland. Mai Group has closed multiple Capitol Hill detached deals at the top of the comp range.")],
        "faqs": [("Is Burnaby a good place to buy real estate?", "For most Greater Vancouver buyers, yes. Burnaby pricing is roughly 15-25% lower than Vancouver-proper for comparable properties, with strong SkyTrain access (Expo + Millennium lines), top-rated schools, and densification in Brentwood + Metrotown driving long-term appreciation."), ("What is the average Burnaby home price?", "2026 benchmark is approximately $1.7M-$2.4M detached (varies widely by neighborhood), $1.05M townhome, $620K-$820K condo. Capitol Hill commands a view premium. Brentwood condos trade higher than Metrotown condos at equivalent square footage."), ("Are Brentwood condos a good investment?", "Brentwood has strong rental demand due to SkyTrain access and density. Cap rates for Brentwood 1BR condos run 3.0-3.8% on stabilized properties. Pre-construction projects vary widely; Mai Group analyzes each on its merits.")],
    },
    {
        "slug": "richmond-realtor",
        "name": "Richmond",
        "title_h1_em": "Richmond BC Realtor",
        "tagline": "Steveston, Brighouse, Riverdale. Ten Richmond sub-areas. The Mai Group sells across all of them.",
        "intro": "Richmond is one of the most multicultural real estate markets in Canada and one of the most pricing-volatile in the Lower Mainland. The Mai Real Estate Group has closed Richmond transactions across Steveston, Brighouse, Riverdale, Terra Nova, Saunders, Broadmoor, Seafair, and Westwind.",
        "subareas": ["Steveston", "Brighouse", "Riverdale", "Terra Nova", "Saunders", "Broadmoor", "Seafair", "Westwind", "Boyd Park", "Hamilton"],
        "benchmarks": [("Detached", "~$1.8M-$2.6M", "Steveston: $2.2M+ · Saunders: $1.9M"), ("Townhome", "~$1.0M-$1.3M", "Newer townhomes premium"), ("Condo (1BR)", "~$580K", "Brighouse/Lansdowne: $620K"), ("Condo (2BR)", "~$795K", "Brighouse 2BR: $850K-$1.1M")],
        "moats": [("Richmond price-volatility expertise", "Richmond has one of the most variable markets in the Lower Mainland because of buyer mix and exposure to international demand cycles. Mai Group has navigated Richmond pricing through three full cycles."), ("Steveston historic neighborhood specialty", "Steveston's heritage character, fishing-village charm, and waterfront premium make it one of Richmond's most desirable areas. Mai Group has closed multiple Steveston detached transactions."), ("Lansdowne / Brighouse SkyTrain density", "The Canada Line transformed Richmond's condo market. Mai Group has tracked Brighouse and Lansdowne pricing transaction-by-transaction since the line opened.")],
        "faqs": [("Is Richmond a good place to buy real estate in 2026?", "Richmond pricing has stabilized after a volatile 2022-2024 stretch. For buyers with patience, Richmond offers strong land value (large lots in Saunders, Seafair, Broadmoor) and emerging condo density around the Canada Line. Mai Group analyzes each Richmond opportunity individually."), ("What is the average Richmond home price?", "2026 benchmark is approximately $1.8M-$2.6M detached (Steveston commands a premium), $1.0M-$1.3M townhome, $580K-$795K condo. Newer Brighouse and Lansdowne condos trade above older stock by 15-25%."), ("Is Steveston worth the premium?", "Steveston commands a 15-25% premium over equivalent Richmond detached pricing because of waterfront access, heritage character, school catchments, and lifestyle. Most Steveston buyers report no regret. Mai Group has closed multiple Steveston transactions.")],
    },
    {
        "slug": "north-vancouver-realtor",
        "name": "North Vancouver",
        "title_h1_em": "North Vancouver Realtor",
        "tagline": "District + City. Lonsdale, Edgemont, Lynn Valley, Deep Cove. The Mai Group covers North Shore detached and townhome alike.",
        "intro": "North Vancouver is two municipalities (City and District) and dozens of distinct neighborhoods stretching from the harbour to the mountains. The Mai Real Estate Group works across Lonsdale, Edgemont, Lynn Valley, Deep Cove, Capilano, Upper Lonsdale, and the Seymour corridor.",
        "subareas": ["Lonsdale", "Edgemont", "Lynn Valley", "Deep Cove", "Capilano", "Upper Lonsdale", "Seymour", "Boulevard"],
        "benchmarks": [("Detached", "~$2.1M-$2.9M", "Edgemont: $2.6M · Deep Cove: $2.4M · Capilano: $2.8M"), ("Townhome", "~$1.4M-$1.8M", "Newer Lynn Valley townhomes premium"), ("Condo (1BR)", "~$680K", "Lonsdale Avenue corridor: $700K"), ("Condo (2BR)", "~$895K", "Lower Lonsdale 2BR: $950K-$1.2M")],
        "moats": [("North Shore detached expertise", "North Van detached pricing has its own logic: view corridors, mountain access, school catchments, lot orientation. Mai Group has closed across Edgemont, Capilano, Lynn Valley, and Deep Cove."), ("Lonsdale corridor density", "Lower Lonsdale and Central Lonsdale have densified rapidly. The Mai Group tracks the transition transaction-by-transaction and advises both pre-construction buyers and resale buyers."), ("Deep Cove + Seymour lifestyle market", "Deep Cove and the Seymour corridor command lifestyle premiums for waterfront, trail access, and seclusion. The Mai Group has closed multiple Deep Cove transactions.")],
        "faqs": [("Is North Vancouver a good place to buy?", "North Vancouver offers strong school quality, mountain and water access, and a distinct lifestyle premium. Pricing runs 5-15% above equivalent Vancouver-proper detached on the West Side, but with larger lots and view exposure. Bridge access to Vancouver is the primary tradeoff."), ("Edgemont vs Lynn Valley?", "Edgemont commands a premium for school catchments and central location; Lynn Valley offers more space, newer inventory, and mountain access at a slightly lower entry point. The right choice depends on family stage and lifestyle priorities."), ("Is Deep Cove worth the commute?", "Deep Cove is roughly 35-45 minutes from downtown Vancouver, depending on traffic. Buyers who choose Deep Cove typically prioritize waterfront access and quiet over commute time. Most do not regret the choice; some downsize to Lonsdale after 5-10 years.")],
    },
    {
        "slug": "west-vancouver-realtor",
        "name": "West Vancouver",
        "title_h1_em": "West Vancouver Luxury Realtor",
        "tagline": "British Properties, Ambleside, Caulfeild, Dundarave. Lower Mainland's luxury benchmark.",
        "intro": "West Vancouver is the highest-priced municipality in the Greater Vancouver region and one of the most luxury-defined real estate markets in Canada. The Mai Real Estate Group works across British Properties, Ambleside, Caulfeild, Dundarave, Sandy Cove, and West Bay.",
        "subareas": ["British Properties", "Ambleside", "Caulfeild", "Dundarave", "Sandy Cove", "West Bay", "Park Royal", "Cypress"],
        "benchmarks": [("Detached (entry)", "~$2.8M-$3.4M", "Ambleside / Dundarave smaller lots"), ("Detached (mid-luxury)", "~$3.5M-$6M", "Caulfeild / Sandy Cove / British Properties lower"), ("Detached (luxury)", "$6M-$15M+", "British Properties view homes / Cypress / waterfront"), ("Townhome / Condo", "~$1.2M-$2.5M", "Ambleside condo and townhome stock")],
        "moats": [("West Vancouver luxury experience", "Mai Group has closed multiple West Van detached transactions in the $3M-$8M range. Custom cinematic listing video produced for every one."), ("Discreet representation", "West Van luxury sellers and buyers expect privacy. Mai Group has experience with off-market private listings and discreet buyer representation."), ("View-corridor pricing literacy", "British Properties and Cypress pricing turns on view-corridor mathematics that most realtors do not understand. Mai Group has the comp library to price accurately.")],
        "faqs": [("What is the average West Vancouver home price?", "2026 benchmark is approximately $3.4M-$3.8M for entry-level detached, $4M-$6M for mid-luxury, and $6M+ for true luxury inventory. British Properties view homes and Cypress luxury inventory regularly transact above $10M. Ambleside and Dundarave condos run $1.2M-$2.5M depending on view and building."), ("Is British Properties worth the premium?", "British Properties commands the highest detached premium in Greater Vancouver because of view corridors, prestige, lot sizes, and zoning protection. Buyers who choose British Properties rarely move out except to other ultra-luxury markets."), ("How does West Van luxury representation differ?", "West Van luxury transactions involve more discretion, more pre-MLS activity, more buyer financial qualification ahead of showings, and more cinematic listing presentation. Mai Group runs the West Van playbook differently than the rest of the Lower Mainland.")],
    },
    {
        "slug": "coquitlam-realtor",
        "name": "Coquitlam",
        "title_h1_em": "Coquitlam Realtor",
        "tagline": "Burke Mountain, Westwood Plateau, Maillardville. Coquitlam family destination market.",
        "intro": "Coquitlam is one of the fastest-growing cities in the Lower Mainland and the most family-purchase-driven municipality in Greater Vancouver. The Mai Real Estate Group works across Burke Mountain, Westwood Plateau, Maillardville, Coquitlam Centre, Eagle Ridge, and Town Centre.",
        "subareas": ["Burke Mountain", "Westwood Plateau", "Maillardville", "Coquitlam Centre", "Eagle Ridge", "Town Centre", "Como Lake"],
        "benchmarks": [("Detached", "~$1.6M-$2.2M", "Burke Mountain new construction premium · Westwood mid"), ("Townhome", "~$1.0M-$1.3M", "Newer Burke Mountain townhomes"), ("Condo (1BR)", "~$520K", "Town Centre / Lougheed: $550K"), ("Condo (2BR)", "~$720K", "Town Centre 2BR: $750K-$950K")],
        "moats": [("Burke Mountain new-construction expertise", "Burke Mountain has been the largest single neighborhood transformation in the Lower Mainland over the last 10 years. Mai Group has tracked it transaction-by-transaction."), ("Family-purchase market specialty", "Coquitlam buyers tend to be families with children planning to stay 10+ years. The Mai Group's buyer process is designed for this customer."), ("SkyTrain Evergreen Line access", "Coquitlam Centre, Burquitlam, and Lougheed condo markets all serve SkyTrain commuters. Mai Group has closed multiple condo transactions across the corridor.")],
        "faqs": [("Is Coquitlam a good place for families?", "Coquitlam consistently ranks among the top family-purchase municipalities in the Lower Mainland. Strong schools (especially Burke Mountain catchments), abundant parks, family-oriented neighborhoods, and detached-home affordability relative to Vancouver-proper. Most Coquitlam family buyers stay 10-15 years."), ("Burke Mountain vs Westwood Plateau?", "Burke Mountain offers newer construction, modern home design, and family-oriented streetscape. Westwood Plateau offers established neighborhoods, mature trees, and slightly larger lots. Both serve families well; the choice often comes down to construction-year preference."), ("Is Coquitlam Centre a good condo investment?", "Coquitlam Centre and surrounding Town Centre condo market has strong rental demand due to SkyTrain access. Cap rates run 3.5-4.0% on stabilized 1BR condos. Pre-construction varies widely.")],
    },
    {
        "slug": "port-coquitlam-realtor",
        "name": "Port Coquitlam",
        "title_h1_em": "Port Coquitlam Realtor",
        "tagline": "First-time buyer entry to Greater Vancouver. Mary Hill, Birchland Manor, Citadel.",
        "intro": "Port Coquitlam is one of the most affordable detached-home markets in Greater Vancouver and a primary first-time-buyer destination. The Mai Real Estate Group works across Mary Hill, Birchland Manor, Citadel, Lincoln Park, Riverwood, and Central Pitt River.",
        "subareas": ["Mary Hill", "Birchland Manor", "Citadel", "Lincoln Park", "Riverwood", "Central Pitt River"],
        "benchmarks": [("Detached", "~$1.3M-$1.7M", "Mary Hill premium · Birchland mid"), ("Townhome", "~$840K-$1.05M", "Newer townhomes premium"), ("Condo (1BR)", "~$450K", "Central Pitt River and Citadel condos"), ("Condo (2BR)", "~$620K", "Central Pitt River 2BR: $640K-$780K")],
        "moats": [("First-time buyer specialty", "Most Port Coquitlam buyers are first-time-with-family. The Mai Group's buyer process specifically supports first-time-buyer mortgage coordination, subject clauses, and inspection navigation."), ("Detached affordability expertise", "Port Coquitlam offers some of the most affordable detached homes in Greater Vancouver. Mai Group has closed multiple Mary Hill and Birchland Manor first-purchase transactions."), ("West Coast Express commute literacy", "WCE access drives part of Port Coquitlam pricing. Mai Group understands the commute-time premium for buyers serving downtown Vancouver workplaces.")],
        "faqs": [("Is Port Coquitlam a good place for first-time buyers?", "Port Coquitlam is one of the strongest first-time-buyer markets in Greater Vancouver. Detached entry pricing under $1.5M, townhomes under $1M, condos under $500K. WCE commute access. Family-oriented neighborhoods. Most first-time buyers stay 7-12 years before upgrading."), ("Mary Hill vs Birchland Manor?", "Mary Hill commands a premium for view potential, larger lots, and quieter streets. Birchland Manor offers entry-level detached pricing and a wider variety of mid-century inventory. Both serve first-time buyers well."), ("How long does West Coast Express take to downtown Vancouver?", "WCE from Port Coquitlam to downtown Waterfront Station is approximately 50 minutes morning rush, with 5-7 trains in each direction. SkyTrain via Coquitlam Centre is an alternative for off-peak commuters.")],
    },
    {
        "slug": "new-westminster-realtor",
        "name": "New Westminster",
        "title_h1_em": "New Westminster Realtor",
        "tagline": "Queen's Park, Sapperton, Quay. The Royal City riverside market.",
        "intro": "New Westminster is the oldest city in Western Canada and one of the most character-driven real estate markets in Greater Vancouver. The Mai Real Estate Group works across Queen's Park, Sapperton, Uptown, Quay, West End, and Brow of the Hill.",
        "subareas": ["Queen's Park", "Sapperton", "Uptown", "Quay", "West End", "Brow of the Hill", "Glenbrooke North", "Connaught Heights"],
        "benchmarks": [("Detached", "~$1.5M-$2.0M", "Queen's Park heritage premium"), ("Townhome", "~$950K-$1.2M", "Sapperton newer townhomes"), ("Condo (1BR)", "~$510K", "Quay waterfront premium · Uptown corridor mid"), ("Condo (2BR)", "~$695K", "Quay 2BR: $750K-$950K")],
        "moats": [("Heritage and character home specialty", "Queen's Park is one of the most heritage-protected neighborhoods in BC. The Mai Group understands the heritage zoning, renovation rules, and character-home valuation premium."), ("Sapperton densification literacy", "Sapperton has densified rapidly along the SkyTrain corridor. Mai Group has tracked the transition transaction-by-transaction."), ("Quay waterfront market", "Quay condos trade on river-view premium that turns on building, floor, and orientation. Mai Group has the comp library to price accurately.")],
        "faqs": [("Is New Westminster a good place to buy real estate?", "New Westminster offers a distinct character-home premium (Queen's Park) alongside affordable condo entry (Uptown) and SkyTrain access. The Royal City has the densest character-home stock in Greater Vancouver and strong long-term appreciation."), ("Queen's Park vs Sapperton?", "Queen's Park is heritage-protected, character-defined, and expensive. Sapperton is densifying, SkyTrain-accessible, and offering newer inventory at lower entry. Most Queen's Park buyers seek character; most Sapperton buyers seek modern convenience."), ("Are Quay condos worth the premium?", "Quay waterfront condos command 15-25% premiums over comparable Uptown condos because of river views, walkability, and lifestyle. Buyers who choose Quay rarely regret it; investors pencil it differently due to lower cap rates than Uptown.")],
    },
]

TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{name} Realtor. Mai Real Estate Group. Top 1% Greater Vancouver.</title>
  <meta name="description" content="{name} real estate by Denise Mai PREC* and the Mai Real Estate Group. Top 1% in Greater Vancouver since 2015. Medallion Club since 2010. Custom listing video, market-trend pricing, free in-person valuation.">
  <link rel="canonical" href="https://andrei170.github.io/denise-mai-demo/{slug}/">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@400;500;600;700&family=Inter:wght@300;400;500;600;700&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="../assets/page.css">
  <script type="application/ld+json">
  {{"@context":"https://schema.org","@type":"FAQPage","mainEntity":{faq_schema}}}
  </script>
</head>
<body>

<header>
  <div class="container nav">
    <a href="../" class="brand">Mai <span>Real Estate Group</span></a>
    <nav class="nav-links">
      <a href="../sellers/">Sellers</a>
      <a href="../buyers/">Buyers</a>
      <a href="../investors/">Investors</a>
      <a href="../#listings">Listings</a>
      <a href="../comparison/">Why us</a>
    </nav>
    <a href="tel:7788580996" class="nav-call">778-858-0996</a>
  </div>
</header>

<div class="container-narrow breadcrumb"><a href="../">Home</a> &middot; <a href="../#neighborhoods">Neighborhoods</a> &middot; {name}</div>

<section class="page-hero">
  <div class="container-narrow">
    <div class="page-eyebrow">Greater Vancouver &middot; {name}</div>
    <h1><em>{title_h1_em}.</em> Top 1% representation in {name}.</h1>
    <p class="page-sub">{tagline}</p>
  </div>
</section>

<div class="container-narrow">
  <div class="answer-block">
    <div class="answer-block-tag">Quick Answer</div>
    <p>The Mai Real Estate Group serves {name} buyers, sellers, and investors with custom listing video, market-trend pricing, and a 12-year-veteran negotiator. Top 1% in Greater Vancouver since 2015. Medallion Club since 2010. RE/MAX Hall of Fame. eXp Realty ICON Agent. Free in-person valuation across {name}. Call 778-858-0996.</p>
  </div>
</div>

<section class="body-content">
  <div class="container-narrow">
    <h2>{name} real estate, in plain English</h2>
    <p>{intro}</p>

    <h2>{name} sub-areas the Mai Group covers</h2>
    <p>{subareas_text}</p>

    <h2>{name} 2026 price benchmarks</h2>
    <table class="data-table">
      <thead><tr><th>Property Type</th><th>Benchmark</th><th>Notes</th></tr></thead>
      <tbody>
        {benchmark_rows}
      </tbody>
    </table>
    <p style="font-size: 13px; color: var(--ink-soft);">INFERRED from 2026 REBGV / Fraser Valley REB market data. Block-level pricing varies. The Mai Group provides specific intelligence in every consultation.</p>

    <h2>What makes the Mai Group the right {name} realtor</h2>
    {moat_blocks}

    <div class="callout">
      <strong>Free in-person {name} valuation</strong>
      <p>The Mai Group offers a no-obligation in-person valuation across {name}. We come to your home, walk through it with you, and provide a written market analysis within 48 hours. No pressure to list.</p>
      <p><a href="../#valuation-form" style="color: var(--white); text-decoration: underline;">Request a valuation &rarr;</a></p>
    </div>
  </div>
</section>

<section class="faq-section">
  <div class="container">
    <h2>{name} <em>real estate FAQ</em></h2>
    {faq_items}
  </div>
</section>

<section class="related">
  <div class="container">
    <h2>Other Lower Mainland Markets</h2>
    <div class="related-grid">
      {related_blocks}
    </div>
  </div>
</section>

<section class="final-cta">
  <div class="container-narrow">
    <h2>Ready to talk {name} <em>real estate?</em></h2>
    <p>Free in-person valuation. Free buyer consultation. We come to you. Reply within one business day.</p>
    <a href="../#valuation-form" class="cta-btn">Request Free Valuation</a>
    <span class="phone-large">778-858-0996</span>
  </div>
</section>

<footer>
  <div class="container">
    <p>&copy; 2026 Mai Real Estate Group &middot; DENISE MAI PREC* &middot; LIC #160106 &middot; <a href="../">Back to homepage</a></p>
  </div>
</footer>

<div class="sticky-actions">
  <a href="https://wa.me/17788580996" target="_blank" rel="noopener" class="sticky-btn wa">W</a>
  <a href="tel:7788580996" class="sticky-btn call">&#9742;</a>
</div>

</body>
</html>
"""


def render(n, all_neighborhoods):
    import json

    benchmark_rows = "\n        ".join(
        f"<tr><td>{ptype}</td><td>{bench}</td><td>{note}</td></tr>"
        for ptype, bench, note in n["benchmarks"]
    )

    moat_blocks = "\n    ".join(
        f"<h3>{title}</h3>\n    <p>{body}</p>"
        for title, body in n["moats"]
    )

    faq_items = "\n    ".join(
        f'<div class="faq-item"><h3>{q}</h3><p>{a}</p></div>'
        for q, a in n["faqs"]
    )

    faq_schema_list = [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
        for q, a in n["faqs"]
    ]
    faq_schema = json.dumps(faq_schema_list)

    subareas_text = " &middot; ".join(n["subareas"])

    others = [o for o in all_neighborhoods if o["slug"] != n["slug"]][:3]
    related_blocks = "\n      ".join(
        f'<a href="../{o["slug"]}/" class="related-card"><div class="related-card-tag">Lower Mainland</div><h3>{o["name"]} Realtor</h3><p>{o["tagline"][:80]}...</p></a>'
        for o in others
    )

    return TEMPLATE.format(
        slug=n["slug"],
        name=n["name"],
        title_h1_em=n["title_h1_em"],
        tagline=n["tagline"],
        intro=n["intro"],
        subareas_text=subareas_text,
        benchmark_rows=benchmark_rows,
        moat_blocks=moat_blocks,
        faq_items=faq_items,
        faq_schema=faq_schema,
        related_blocks=related_blocks,
    )


def main():
    base = os.path.dirname(os.path.abspath(__file__))
    for n in NEIGHBORHOODS:
        path = os.path.join(base, n["slug"], "index.html")
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(render(n, NEIGHBORHOODS))
        print(f"Wrote {n['slug']}/index.html")


if __name__ == "__main__":
    main()
