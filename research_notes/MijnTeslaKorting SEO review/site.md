# Public website and buyer information

## Which website matches this project?

### Takeaway

The Belgian domain returns HTTP 200 from Netlify. Its HTML title matches the GitHub project name, and its application links to Christophe’s Belgian referral. [Homepage](https://mijnteslakorting.be/) · [Published application](https://mijnteslakorting.be/assets/index-CIGDeKxJ.js)

### Cited Findings

- The initial HTML specifies English, a project slug as the page title, a Lovable template description and an empty application root. The JavaScript sets a different title, description and canonical after rendering. Its canonical comes from the visitor’s URL, including any query string. [Homepage](https://mijnteslakorting.be/) · [Published application](https://mijnteslakorting.be/assets/index-CIGDeKxJ.js)
- The public sitemap endpoint returns HTTP 404. [Sitemap endpoint](https://mijnteslakorting.be/sitemap.xml)

### Inferences

- Serve the Dutch title, summary, one fixed homepage canonical and the guide content in the initial document. This makes the guide accessible during a first fetch and without JavaScript.

### Gaps

- The public deployment establishes the served website and its content. It does not establish where its original editable source is stored.

## Which updates would help a buyer?

### Takeaway

The most urgent edit is to remove the prominently displayed countdown to 1 January 2025 and revise the fixed €500 promise. Tesla’s Belgian eligibility list currently specifies Model 3 and Model Y. [Published application](https://mijnteslakorting.be/assets/index-CIGDeKxJ.js) · [Tesla Belgium](https://www.tesla.com/nl_be/support/refer-and-earn)

### Cited Findings

- The countdown runs against its past deadline. The homepage promises automatic €500 savings, including on Model X. Tesla Belgium specifies new qualifying custom orders or new inventory cars and excludes certified used vehicles. [Published application](https://mijnteslakorting.be/assets/index-CIGDeKxJ.js) · [Tesla Belgium](https://www.tesla.com/nl_be/support/refer-and-earn)
- The programme requires an eligible first-time purchase and the referral link before placing the order. The referrer can receive a benefit. Tesla provides no guaranteed euro amount on its Belgian support page. [Tesla Belgium](https://www.tesla.com/nl_be/support/refer-and-earn)
- The two buttons on each model card promise ordering and browsing inventory but share exactly one referral destination. The instructions section is an image, the footer ascribes copyright to Tesla and the homepage describes itself as official. [Published application](https://mijnteslakorting.be/assets/index-CIGDeKxJ.js)

### Inferences

- Explain what counts as an eligible purchase using readable text, identify Christophe’s referral interest, and use one accurately labelled link. An appropriate Dutch label is “Bekijk je actuele voordeel bij Tesla”.

### Gaps

- The precise current offer attached to the personal referral URL could not be verified and may vary. Direct the visitor to check their personal quote at Tesla. [Referral destination](https://www.tesla.com/nl_be/referral/christophe45860)
