# Structured data

Structured data makes a page eligible for a richer result and helps machines read facts. It does not raise rankings by itself. Give one answer per template.

## Rules

1. **Only facts that are visible on the page.** Markup for content the visitor cannot see is a guideline violation. Leave a placeholder the owner must fill (`"REPLACE: logo URL"`) rather than guess a value.
2. **Valid JSON first.** A trailing comma discards the whole block. Parse every block before judging its content.
3. **Keep valid ratings.** A product's `aggregateRating` backed by reviews shown on that page stays. Never remove it to "clean up". When the markup carries a rating the page does not show, the fix is to display the real reviews, or to ask the owner where the figure comes from. Removal is the last resort.
4. **Flag self-serving ratings.** An `Organization` or `LocalBusiness` rating the business itself, on its own site, is not eligible for review stars. Say so; recommend moving the effort to product-level reviews or third-party profiles.
5. **Do not promise a rich result.** Eligibility is not display.
6. **Auditing a local or staging host:** write production URLs as `REPLACE: production origin`, never the test host.
7. **Check the current list before recommending a type.** Google retires rich results regularly. The list is in Google's Search Gallery; known retirements are in [sources.md](sources.md).
8. **Validate** with the Rich Results Test (eligibility) and the Schema Markup Validator (syntax) before calling a block done.

## By template

**Homepage.** The most precise type that is true: `OnlineStore` for a shop, `LocalBusiness` or its subtype for a physical business, otherwise `Organization`. Include `name`, `url`, `logo`, and `sameAs` for real profiles only. Add `WebSite` with `name` for the site name.

```json
{
  "@context": "https://schema.org",
  "@type": "OnlineStore",
  "name": "REPLACE: brand name as shown on the site",
  "url": "https://www.example.com/",
  "logo": "REPLACE: absolute URL of the logo file",
  "sameAs": ["REPLACE: each real profile URL, or delete this line"]
}
```

**Product.** `Product` with `name`, `image`, `description`, and `offers` (`price`, `priceCurrency`, `availability`, `url`). Add `aggregateRating` and `review` only when reviews are displayed on that page.

```json
{
  "@context": "https://schema.org",
  "@type": "Product",
  "name": "Product name as in the H1",
  "image": ["https://www.example.com/img/product.jpg"],
  "description": "The page's own description.",
  "brand": {"@type": "Brand", "name": "Brand"},
  "offers": {
    "@type": "Offer",
    "url": "https://www.example.com/products/product",
    "price": "68.00",
    "priceCurrency": "USD",
    "availability": "https://schema.org/InStock"
  }
}
```

**Service.** `Service` with `provider`, `areaServed` and `serviceType`. No rich result is tied to it; it clarifies the entity.

**Article.** `BlogPosting` or `Article` with `headline`, `datePublished`, `dateModified`, `image`, and `author` as a `Person` with a `url` to their bio page. If the page has no named author, the fix is the byline, not the markup: ask the owner who wrote it.

```json
{
  "@context": "https://schema.org",
  "@type": "BlogPosting",
  "headline": "Headline as in the H1",
  "datePublished": "2026-03-04",
  "dateModified": "2026-09-18",
  "author": {"@type": "Person", "name": "REPLACE: the real author", "url": "REPLACE: their bio page"}
}
```

**Breadcrumb.** `BreadcrumbList` matching the visible trail, on every page below the homepage.

```json
{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [
    {"@type": "ListItem", "position": 1, "name": "Category", "item": "https://www.example.com/category"},
    {"@type": "ListItem", "position": 2, "name": "Product name"}
  ]
}
```

## Retired or restricted

Markup for these is harmless, and produces nothing in Google Search: FAQ, HowTo, sitelinks search box, course info, estimated salary, learning video, special announcement, vehicle listing, practice problems. Do not recommend adding them for a search result. A visible FAQ section can still be worth having for readers. Dates and sources: [sources.md](sources.md).
