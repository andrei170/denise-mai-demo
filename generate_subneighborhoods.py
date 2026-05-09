"""Generate 5 sub-neighborhood pillar pages."""
import os
import json

SUBS = [
    {
        "slug": "yaletown-realtor",
        "name": "Yaletown",
        "parent_slug": "vancouver-realtor",
        "parent_name": "Vancouver",
        "tagline": "Vancouver's most lifestyle-defined downtown neighbourhood. Brick warehouses converted to luxury lofts.",
        "intro": "Yaletown is the densest, most lifestyle-defined neighbourhood in downtown Vancouver. Originally a railyard converted into Victorian-era brick warehouses, then converted again into mixed-use loft + condo + retail in the 1990s and 2000s. Yaletown today is one of Vancouver's premium-pricing condo markets and home to many of the city's most desirable lofts.",
        "benchmarks": [("Loft (1BR converted)", "$700K-$1.1M", "1BR brick lofts: 600-900 sqft"), ("Loft (2BR / Penthouse)", "$1.4M-$3.5M+", "Top-floor lofts trade as luxury inventory"), ("New-construction condo (1BR)", "$760K-$950K", "2015+ buildings command premium"), ("New-construction condo (2BR)", "$1.0M-$1.6M", "Best buildings: $1.4M-$1.8M")],
        "moats": [("Yaletown loft conversion expertise", "Yaletown's heritage brick lofts trade differently than new-construction condos. The Mai Group has closed multiple Yaletown loft transactions."), ("Building-by-building knowledge", "Yaletown's 50+ buildings each trade differently. Strata fees, building condition, parking, view corridors all vary widely. Mai Group has the comp library."), ("Lifestyle-buyer specialty", "Yaletown buyers are typically 28-45 year-old professionals who prioritize walkability, dining, and downtown lifestyle. The Mai Group's buyer process is designed for this client.")],
        "faqs": [("Is Yaletown a good place to buy a condo?", "Yaletown commands a 10-25% premium over equivalent downtown condos because of lifestyle, walkability, and density of restaurants, gyms, and SkyTrain access. Buyers who prioritize urban lifestyle and proximity to work choose Yaletown. Most stay 5-10 years."), ("What is the average Yaletown loft price?", "1BR converted brick lofts run $700K-$1.1M in 2026. 2BR and penthouse-level lofts range $1.4M-$3.5M+. New-construction Yaletown condos run higher per square foot but lower in absolute price for smaller floorplans."), ("Yaletown loft vs new-construction condo?", "Lofts offer character, exposed brick, larger ceilings, and unique floorplans but older infrastructure. New construction offers efficiency, amenities, and warranty but standardized layouts. Most Yaletown buyers have a strong preference one way or the other.")],
    },
    {
        "slug": "kitsilano-realtor",
        "name": "Kitsilano",
        "parent_slug": "vancouver-realtor",
        "parent_name": "Vancouver",
        "tagline": "Beach. Yoga. West Side schools. Vancouver's family-favourite Westside neighbourhood.",
        "intro": "Kitsilano sits on Vancouver's West Side between English Bay and 4th Avenue, anchored by Kits Beach and Vanier Park. The neighbourhood blends character heritage homes, mid-century apartment buildings, and modern townhomes. Kitsilano is one of Vancouver's most family-purchase-driven West Side neighbourhoods, attracting buyers prioritizing beach access, top-rated schools, and the active outdoor lifestyle.",
        "benchmarks": [("Detached", "$2.8M-$5.5M", "Heritage character premium · West-of-Trafalgar premium"), ("Townhome", "$1.5M-$2.4M", "Newer townhomes: $1.8M+"), ("Condo (1BR)", "$700K-$950K", "Mid-century apartment vs newer condo"), ("Condo (2BR)", "$1.0M-$1.5M", "Beach-view buildings command premium")],
        "moats": [("Kitsilano character home expertise", "Kitsilano's heritage character homes (1910s-1940s) trade on lot size, character preservation, and renovation potential. Mai Group has closed multiple Kits character home transactions."), ("Family-buyer specialty", "Kits buyers are typically families with kids prioritizing beach access, community, and West Side school catchments (Henry Hudson, Kitsilano Secondary). Mai Group's buyer process serves this client."), ("Beach-view property literacy", "Kits beach-view buildings trade at significant premiums that turn on building, floor, orientation, and view corridor. Mai Group has the comp library to price accurately.")],
        "faqs": [("Is Kitsilano a good place for families?", "Kitsilano consistently ranks as one of Vancouver's most family-friendly West Side neighbourhoods. Beach and park access, top-rated schools, walkable retail strips on 4th Avenue and West Broadway, and proximity to UBC make it desirable for buyers planning to stay 10+ years."), ("What is the average Kitsilano home price?", "2026 benchmark is approximately $2.8M-$5.5M for detached (varies widely by lot size and character preservation), $1.5M-$2.4M for townhomes, $700K-$1.5M for condos. West-of-Trafalgar Street commands a notable premium."), ("Kitsilano vs Point Grey for families?", "Both are top West Side family neighbourhoods. Point Grey commands a higher detached premium and offers Pacific Spirit Park access. Kitsilano offers beach + walkable retail + slightly more accessible entry pricing. Family stage and lifestyle preferences typically decide.")],
    },
    {
        "slug": "steveston-realtor",
        "name": "Steveston",
        "parent_slug": "richmond-realtor",
        "parent_name": "Richmond",
        "tagline": "Historic fishing-village charm. Waterfront premium. One of Richmond's most desirable neighbourhoods.",
        "intro": "Steveston sits at the southwestern tip of Richmond, where the Fraser River meets the Strait of Georgia. The historic fishing village is one of the most lifestyle-defined neighbourhoods in the Lower Mainland, anchored by the Steveston boardwalk, fishing pier, and heritage cannery district. Steveston commands a 15-25% premium over equivalent Richmond detached pricing.",
        "benchmarks": [("Detached", "$1.9M-$2.8M", "Waterfront premium · Heritage character premium"), ("Townhome", "$1.1M-$1.5M", "Newer townhomes near boardwalk"), ("Condo (1BR)", "$620K-$780K", "Boardwalk-adjacent buildings"), ("Condo (2BR)", "$820K-$1.1M", "Waterfront-view buildings premium")],
        "moats": [("Steveston historic-character expertise", "Steveston's heritage character homes (some dating to early 1900s cannery era) trade on history, preservation, and waterfront proximity. Mai Group has closed multiple Steveston character home transactions."), ("Waterfront pricing literacy", "Steveston waterfront and boardwalk-adjacent properties trade at premiums that turn on view corridor, floodplain considerations, and walking distance to the pier. Mai Group has the comp library."), ("Family + downsizer market", "Steveston buyers split between families wanting heritage character and downsizers wanting walkable village lifestyle. Mai Group serves both client profiles.")],
        "faqs": [("Is Steveston worth the premium?", "Steveston commands a 15-25% premium over equivalent Richmond detached because of waterfront, heritage character, walkable village retail, and school catchments (Lord Byng Elementary, Steveston-London Secondary). Most Steveston buyers report no regret."), ("What is the average Steveston home price?", "2026 benchmark approximately $1.9M-$2.8M for detached (waterfront and heritage homes premium), $1.1M-$1.5M townhomes, $620K-$1.1M condos. Boardwalk-adjacent buildings trade higher than equivalent inland buildings."), ("How does Steveston compare to other Richmond neighbourhoods?", "Steveston is Richmond's most lifestyle-defined and heritage-rich neighbourhood, commanding the highest pricing premiums. Other Richmond neighbourhoods (Brighouse, Saunders, Riverdale) offer different value propositions: condo density, larger lots, or affordability.")],
    },
    {
        "slug": "edgemont-realtor",
        "name": "Edgemont",
        "parent_slug": "north-vancouver-realtor",
        "parent_name": "North Vancouver",
        "tagline": "North Van's most prestigious neighbourhood. Top-tier school catchments. Walkable village retail.",
        "intro": "Edgemont Village sits in the District of North Vancouver, anchored by a walkable mid-century retail strip and top-rated school catchments. Edgemont is consistently rated among the most desirable North Shore neighbourhoods because of school quality (Highlands Elementary, Handsworth Secondary), large lots, mature tree canopy, and proximity to mountain trails.",
        "benchmarks": [("Detached (entry)", "$2.4M-$3.0M", "Smaller lots · Updated heritage homes"), ("Detached (mid)", "$3.0M-$4.5M", "Standard Edgemont single-family inventory"), ("Detached (luxury)", "$4.5M-$8M+", "Luxury Edgemont homes with views"), ("Townhome / Condo", "$1.3M-$2.0M", "Limited Edgemont townhome inventory")],
        "moats": [("Edgemont detached expertise", "Edgemont detached pricing turns on school catchments, lot size, view corridors, and renovation history. Mai Group has closed multiple Edgemont detached transactions."), ("Family-with-school-age-kids specialty", "Edgemont's primary buyer demographic is families with school-age children targeting Handsworth Secondary catchment. The Mai Group's buyer process is designed for this client."), ("North Shore lifestyle market literacy", "Edgemont buyers expect a specific lifestyle: trail access, mountain views, walkable village. Mai Group understands and represents this market.")],
        "faqs": [("Is Edgemont a good place for families?", "Edgemont consistently ranks among the most family-desirable neighbourhoods in Greater Vancouver. Top school catchments (Highlands Elementary, Handsworth Secondary), large lots, walkable village retail, mountain trail access. Most Edgemont families stay 15+ years."), ("What is the average Edgemont home price?", "2026 benchmark approximately $2.4M-$8M+ depending on lot size, view, and renovation. Most family-purchase Edgemont detached transactions sit in the $3M-$4.5M range. Luxury Edgemont homes with views regularly trade above $5M."), ("Edgemont vs Lynn Valley?", "Edgemont commands a premium for the village walkability and school catchment depth. Lynn Valley offers more space, slightly newer inventory, and lower entry pricing. Both serve families well; the choice often comes down to specific school target.")],
    },
    {
        "slug": "british-properties-realtor",
        "name": "British Properties",
        "parent_slug": "west-vancouver-realtor",
        "parent_name": "West Vancouver",
        "tagline": "Lower Mainland's most prestigious view-corridor luxury market. The benchmark Vancouver luxury neighbourhood.",
        "intro": "The British Properties is the highest-pricing residential neighbourhood in Greater Vancouver and one of the most established luxury markets in Western Canada. Originally developed in the 1930s by the Guinness family on the slopes of West Vancouver, the neighbourhood is anchored by view corridors, large lots, and zoning protection that has preserved its character for nearly a century.",
        "benchmarks": [("Detached (entry)", "$3.2M-$4.5M", "Smaller lots · Lower elevation"), ("Detached (mid-luxury)", "$4.5M-$8.0M", "Mid-elevation view homes"), ("Detached (luxury)", "$8M-$15M+", "Top-tier view corridors · Premium lots"), ("Detached (ultra-luxury)", "$15M-$50M+", "Trophy properties · Waterfront-equivalent views")],
        "moats": [("British Properties view-corridor expertise", "British Properties pricing is fundamentally view-corridor mathematics that most realtors do not understand. Lot orientation, elevation, vegetation, and adjacent-property height restrictions all turn into pricing dollars. Mai Group has the comp library."), ("Discreet luxury representation", "British Properties luxury sellers and buyers expect privacy, off-market activity, and discreet pre-MLS coordination. Mai Group has experience with private listings and discreet representation."), ("Multi-million-dollar transaction history", "Mai Group has closed multiple West Van detached transactions in the $3M-$8M range and has access through the eXp network to ultra-luxury inventory not visible on MLS.")],
        "faqs": [("What is the average British Properties home price?", "2026 benchmark ranges $3.2M for entry-level smaller-lot homes to $15M+ for luxury view homes. Trophy properties on premier view corridors regularly trade above $20M. The British Properties has the highest detached average price in Greater Vancouver."), ("Is the British Properties worth the premium?", "British Properties commands the highest detached premium in Greater Vancouver because of view corridors, prestige, lot sizes, mature tree canopy, and zoning protection that preserves character. Buyers who choose British Properties rarely move out except to other ultra-luxury markets."), ("How is British Properties luxury representation different?", "British Properties transactions involve more discretion, more pre-MLS activity, more buyer financial qualification ahead of showings, and significantly more cinematic listing presentation. Mai Group runs a different playbook for British Properties than the rest of the Lower Mainland.")],
    },
]

TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{name} Realtor. Mai Real Estate Group. Top 1% {parent_name}.</title>
  <meta name="description" content="{name} real estate by Denise Mai PREC* and the Mai Real Estate Group. {parent_name} sub-neighbourhood specialist. Top 1% in Greater Vancouver since 2015. Custom listing video, market-trend pricing, free in-person valuation.">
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
      <a href="../mortgage-calculator/">Mortgage Calc</a>
      <a href="../comparison/">Why us</a>
    </nav>
    <a href="tel:7788580996" class="nav-call">778-858-0996</a>
  </div>
</header>

<div class="container-narrow breadcrumb"><a href="../">Home</a> &middot; <a href="../{parent_slug}/">{parent_name}</a> &middot; {name}</div>

<section class="page-hero">
  <div class="container-narrow">
    <div class="page-eyebrow">{parent_name} Sub-Neighbourhood &middot; {name}</div>
    <h1><em>{name} realtor</em> in the top 1% of Greater Vancouver.</h1>
    <p class="page-sub">{tagline}</p>
  </div>
</section>

<div class="container-narrow">
  <div class="answer-block">
    <div class="answer-block-tag">Quick Answer</div>
    <p>The Mai Real Estate Group serves {name} buyers and sellers with custom listing video, market-trend pricing, and a 12-year-veteran negotiator. Top 1% in Greater Vancouver since 2015. Medallion Club since 2010. Free in-person {name} valuation. Call 778-858-0996.</p>
  </div>
</div>

<section class="body-content">
  <div class="container-narrow">
    <h2>{name} real estate, in plain English</h2>
    <p>{intro}</p>

    <h2>{name} 2026 price benchmarks</h2>
    <table class="data-table">
      <thead><tr><th>Property Type</th><th>Range</th><th>Notes</th></tr></thead>
      <tbody>
        {benchmark_rows}
      </tbody>
    </table>
    <p style="font-size: 13px; color: var(--ink-soft);">INFERRED from 2026 REBGV / Fraser Valley REB market data. Sub-neighbourhood block-level pricing varies. The Mai Group provides specific intelligence in every consultation.</p>

    <h2>What makes the Mai Group the right {name} realtor</h2>
    {moat_blocks}

    <div class="callout">
      <strong>Free in-person {name} valuation</strong>
      <p>The Mai Group offers a no-obligation in-person valuation across {name} and the wider {parent_name} area. We come to your home, walk through it with you, and provide a written market analysis within 48 hours.</p>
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
    <h2>Other {parent_name} & Lower Mainland Markets</h2>
    <div class="related-grid">
      <a href="../{parent_slug}/" class="related-card"><div class="related-card-tag">Parent City</div><h3>{parent_name} Realtor</h3><p>The full {parent_name} city pillar covering all sub-neighbourhoods.</p></a>
      <a href="../sellers/" class="related-card"><div class="related-card-tag">For Sellers</div><h3>Sell {name} faster, for more</h3><p>Custom listing video, market-trend pricing, 12-year-veteran negotiator.</p></a>
      <a href="../buyers/" class="related-card"><div class="related-card-tag">For Buyers</div><h3>Buy in {name}</h3><p>Off-market access, neighbourhood intelligence, walk-away expertise.</p></a>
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


def render(n):
    benchmark_rows = "\n        ".join(f"<tr><td>{p}</td><td>{b}</td><td>{note}</td></tr>" for p, b, note in n["benchmarks"])
    moat_blocks = "\n    ".join(f"<h3>{t}</h3>\n    <p>{b}</p>" for t, b in n["moats"])
    faq_items = "\n    ".join(f'<div class="faq-item"><h3>{q}</h3><p>{a}</p></div>' for q, a in n["faqs"])
    faq_schema = json.dumps([{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in n["faqs"]])
    return TEMPLATE.format(slug=n["slug"], name=n["name"], parent_slug=n["parent_slug"], parent_name=n["parent_name"], tagline=n["tagline"], intro=n["intro"], benchmark_rows=benchmark_rows, moat_blocks=moat_blocks, faq_items=faq_items, faq_schema=faq_schema)


def main():
    base = os.path.dirname(os.path.abspath(__file__))
    for n in SUBS:
        path = os.path.join(base, n["slug"], "index.html")
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(render(n))
        print(f"Wrote {n['slug']}/index.html")


if __name__ == "__main__":
    main()
