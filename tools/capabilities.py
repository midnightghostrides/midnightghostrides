"""Inserts the Capabilities sections (SEO / GEO / AIO, booking, delivery, mail) before the Video section."""
R = 'README.md'
sec = '''<h2 id="capabilities">🧩 Capabilities</h2>

What a business site needs beyond the design, each backed by a live project.

<h3 id="seo">🔎 SEO · GEO · AIO</h3>

Found by search engines (**SEO**), quoted by AI answer engines such as ChatGPT, Perplexity and Gemini (**GEO**, generative engine optimisation), and picked up by AI overviews and assistants (**AIO**).

| Layer | What I set up | Where it runs |
|---|---|---|
| **SEO** | Sitemaps, robots.txt, canonical and hreflang links, share images, per-page titles and descriptions | Pain et Pinot (7 languages), Midnight Ghost (EN + FR) |
| **SEO** | Google Search Console and Bing Webmaster Tools: site verified, sitemap submitted | Midnight Ghost |
| **Structured data** | JSON-LD: Restaurant, Menu, MenuItem, Offer, OpeningHours, FAQPage, ReserveAction, BreadcrumbList; Person, ProfilePage, FAQPage | Pain et Pinot, Midnight Ghost |
| **GEO** | `llms.txt` and `llms-full.txt`: the whole site as plain text an AI can quote, with facts, prices, hours and FAQ | Pain et Pinot, Midnight Ghost |
| **AIO** | robots.txt that welcomes AI crawlers, pages prerendered as static HTML so bots read them without JavaScript, visible FAQ written as direct answers | Midnight Ghost, Pain et Pinot |

<h3 id="booking">📅 Booking system</h3>

A full table-booking flow, built into the Pain et Pinot site.

```mermaid
flowchart LR
    A([Guest<br/>booking form]) --> B[Checks<br/>date, time, guests, spam trap]
    B --> C[(Database<br/>booking PP-XXXXXX)]
    C --> D[Emails<br/>guest: request received<br/>owner: new booking]
    D --> E[Owner board<br/>confirm or decline]
    E --> F[Email to guest<br/>with PDF]
    F --> G([Guest link<br/>view or cancel])
    E --> H[Invoice<br/>PDF with VAT]
```

- Booking form in 7 languages, with validation and a hidden spam trap
- Every booking gets a reference (`PP-XXXXXX`) and a private link where the guest can view or cancel it
- Owner panel behind a login: bookings board with confirm, decline and complete, plus invoices with VAT as PDF
- Works without a database too: requests can go to a webhook, and the form falls back to phone and Instagram

<h3 id="delivery">🛵 Delivery system</h3>

The delivery board inside the owner panel, ready for when delivery opens: orders move **New → Preparing → On the way → Delivered** with one tap. <sub>🌙 In progress: the board is built, delivery is not live yet.</sub>

<h3 id="mail">✉️ Mail</h3>

| What | How |
|---|---|
| Booking emails | "Request received" to the guest, "new booking" to the owner, then confirmed / declined / cancelled updates |
| Attachments | Booking confirmation and invoices sent as PDF |
| Templates | Branded HTML emails with a plain-text version, previewed locally before sending |
| Sending | SMTP through Resend or the restaurant's own mail host (IONOS), from the restaurant's own address |
| Contact forms | Midnight Ghost site: the form delivers to an inbox through Web3Forms, no server needed |

<p>
<img src="https://img.shields.io/badge/Google%20Search%20Console-verified-9d8cff?style=flat-square&labelColor=12102a&logo=googlesearchconsole&logoColor=white" alt="Google Search Console">
<img src="https://img.shields.io/badge/Bing%20Webmaster-verified-9d8cff?style=flat-square&labelColor=12102a&logo=microsoftbing&logoColor=white" alt="Bing Webmaster Tools">
<img src="https://img.shields.io/badge/Schema.org-JSON--LD-9d8cff?style=flat-square&labelColor=12102a&logo=schemadotorg&logoColor=white" alt="Schema.org">
<img src="https://img.shields.io/badge/llms.txt-GEO-9d8cff?style=flat-square&labelColor=12102a" alt="llms.txt">
<img src="https://img.shields.io/badge/PostgreSQL-bookings-9d8cff?style=flat-square&labelColor=12102a&logo=postgresql&logoColor=white" alt="PostgreSQL">
<img src="https://img.shields.io/badge/Resend-SMTP-9d8cff?style=flat-square&labelColor=12102a&logo=resend&logoColor=white" alt="Resend">
<img src="https://img.shields.io/badge/PDF-invoices-9d8cff?style=flat-square&labelColor=12102a" alt="PDF invoices">
</p>

<h2 id="video">'''
m = open(R, encoding='utf-8').read()
assert 'id="capabilities"' not in m
m = m.replace('<h2 id="video">', sec, 1)
m = m.replace('· [Collaborations](#collabs) ·', '· [Collaborations](#collabs) · [SEO · GEO · AIO](#seo) · [Booking](#booking) · [Delivery](#delivery) · [Mail](#mail) ·', 1)
m = m.replace('''    Video and AI creative''', '''    SEO GEO AIO
      Sitemaps and hreflang
      Search Console and Bing
      JSON-LD structured data
      llms.txt for AI answers
    Booking system
      Form in 7 languages
      Owner board and PDF invoices
      Guest manage and cancel link
    Delivery system
      New to Delivered order board
    Mail
      Transactional emails
      PDF attachments
      Contact forms
    Video and AI creative''', 1)
m = m.replace('icons?i=py,ts,js,html,css,nodejs,react,nextjs,tailwind,vite,vercel', 'icons?i=py,ts,js,html,css,nodejs,react,nextjs,tailwind,vite,postgres,vercel', 1)
open(R, 'w', encoding='utf-8').write(m)
print('ok')
