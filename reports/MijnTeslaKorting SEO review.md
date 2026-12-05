# MijnTeslaKorting SEO and GEO review

## Referral preview and second live audit

The live homepage rose from **67/100 to 87/100** on 5 December 2026. Both production audits used GEO Optimizer 4.31.2, scoring version 5, on the same URL. Mobile Lighthouse SEO remained **100/100**. All 13 published files matched the built release. [Live referral preview](https://mijnteslakorting.be/#referralpagina) · [Published commit](https://github.com/ChristopheVercarre/tesla-korting-gids/commit/71d0e4e3f1ed6bfcc9c6bbfdbf62b533caea0aa4)

| GEO category | Previous | Current |
| --- | ---: | ---: |
| Publisher and brand identification | 0/12 | 6/12 |
| Machine-readable guide | 0/6 | 6/6 |
| Structured data | 8/14 | 11/14 |
| Content | 13/14 | 14/14 |
| Google AI readiness | 19/20 | 20/20 |
| AI discovery | 0/3 | 1/3 |
| Robots | 14/14 | 14/14 |
| Metadata | 11/11 | 11/11 |
| Other signals | 5/6 | 5/6 |
| Deductions | −3 | −1 |

The earlier site used an image to explain the referral process. The first revision kept the personal referral link and replaced the image with written instructions because the old €500 offer could not be verified. The second release restores the two model cards, photographs and distinct configuration and stock destinations. The personal referral page showed 1,000 free Supercharging kilometres for each model when checked on 5 December 2026. The guide dates that observation and links to the current offer. [Tesla referral page](https://www.tesla.com/nl_be/referral/christophe45860) · [Full audit JSON](GEO%20audit%20with%20referral%20preview.json)

## Initial production result on 5 December 2026

The homepage GEO score rose from **39/100 to 67/100**, a gain of **28 points**. Both runs used GEO Optimizer 4.31.2, scoring version 5, on the same public homepage. The largest gains came from content (2 to 13 points), structured data (0 to 8), Google AI readiness (14 to 19) and metadata (7 to 11). The new page supplied 321 words and seven headings in the initial HTML. [Before audit](GEO%20audit%20before%20deployment.json) · [After audit](GEO%20audit%20after%20deployment.json)

Netlify published commit `0795c61` from the connected repository’s `main` branch. All eight production files matched the commit byte for byte, including the homepage, sitemap and robots.txt. [Production deployment](https://app.netlify.com/projects/mijnteslakorting/deploys/6b13c5a51bd8134469f6ddfb) · [GitHub commit](https://github.com/ChristopheVercarre/tesla-korting-gids/commit/0795c6123115a99c83a1ebd05f787631ed17f68a)

## Baseline on 4 December 2026

On 4 December 2026, the live homepage scored **100/100 in mobile Lighthouse SEO**. Its initial HTML described the page as “Lovable Generated Project.” Lighthouse checks that a description exists, so that placeholder can pass. A separate GEO Optimizer audit of the public homepage scored **39/100**. The local revision retained the 100/100 Lighthouse score. [Live homepage](https://mijnteslakorting.be/) · [Lighthouse description audit](https://developer.chrome.com/docs/lighthouse/seo/meta-description)

## Correct the offer before buyers order

The previous page counted down to **1 January 2025** and promised **€500**, including on Model X. Tesla Belgium currently lists Model 3 and Model Y and instructs eligible first-time buyers to use the referral link before ordering. The published guide replaces the expired promotion with those steps, tells buyers where to check their actual benefit, and discloses Christophe’s interest in the referral. [Published guide](https://mijnteslakorting.be/) · [Tesla Belgium](https://www.tesla.com/nl_be/support/refer-and-earn)

## Make the guide readable on the first fetch

The connected repository contained no source. The published version serves the Dutch guide, page title, description and canonical URL directly in HTML. Tracking parameters preserve the same canonical homepage. The local sitemap, mobile and desktop layout, referral-link copy button and JavaScript-disabled page passed verification.

## Measure visibility after publication

Submit the sitemap in Search Console and inspect the homepage. After Google recrawls it, confirm that Google selected the intended canonical. Compare Belgian search impressions and clicks for the homepage over the next 28 days with the preceding 28 days. [Google Search Console guide](https://developers.google.com/search/docs/monitor-debug/search-console-start)
