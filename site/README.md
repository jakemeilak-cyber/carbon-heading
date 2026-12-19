# carbonheading.com

Static site. No build step needed to host: upload this folder as it is.

- Host: any static host (Cloudflare Pages, Netlify, GitHub Pages). Point carbonheading.com at it.
- Contact form: set FORM_ENDPOINT and BOOKING_URL in assets/contact.js. Until then the form prepares an email.
- 404: most hosts pick up 404.html automatically.
- After launch: add the domain to Google Search Console and submit /sitemap.xml.

The source (page text, build script, tests) lives in the project's src folder; rebuild with `python3 src/build.py`.
See the Carbon Heading handbook for everything else.

## Brand
- Logo: a lowercase "ch" on a navy tile with the top-right corner cut at 45 degrees. The letters are outlined paths, so it needs no font. Files: assets/favicon.svg, assets/logo.png (512 px app icon), assets/og.png (1200 x 630 sharing image).
- Colours: navy #021932, paper #F6F6F7, slate #5B6676, rule #DFE2E6, mist #E9EDF1. Red #B42318 and green #157347 only mark covered or exempt results.
- Type: Inter Tight for headings and figures, Inter for body and UI, both self-hosted in assets/fonts.
- Motif: the same 45-degree cut corner on filled buttons, the quick-check panel, dark side panels and the highlighted price.
- Photos: our own, in assets/img as WebP, cropped and saved fresh so no camera or GPS metadata is published. Shots that show an airline livery are not used.

## Services
The service catalogue (names, prices, what is included) lives in one list, SERVICES in src/pages.py. It drives the services page, the "Which service do you need?" chooser, the home page teaser and the service options on the contact form. Change a price there and rebuild.
