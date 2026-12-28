#!/usr/bin/env python3
"""Builds the BookedUp pages for each kind of business: bookedup/<slug>/index.html.

Edit the TRADES list below, then run:  python3 tools/build-trade-pages.py
Screens come from bookedup/media/trades/<slug>-1.jpg, -2.jpg, -3.jpg (real app renders with made-up businesses).
"""
import html
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# slug, menu name, page title, h1, intro (from the matching Google Play listing), the words the app uses,
# screen captions, six feature cards (title, text), the trade's FAQ (question, answer).
TRADES = [
    dict(
        slug='barbers', menu='Barbers', who='barbers and barbershops',
        title='Barber booking app: BookedUp, $10 once with no monthly fee',
        h1='The appointment book made for barbers.',
        intro='Fades, beards and shaves booked in seconds, reminders sent from your own number, and checkout with Cash App, Venmo and tips, all on your phone.',
        shots=['Your month and today\'s chair', 'Your day, hour by hour', 'Your cuts and prices'],
        cards=[
            ('Book walk-ins and regulars fast', 'Tap a time on your day and pick the cut. Skin fade 45 minutes, beard trim 20: lengths and prices fill in for you. Drag to move a client when the day shifts.'),
            ('Fewer no-shows', 'Reminder texts go out from your own number, so clients know it\'s you and can reply. No mystery short codes.'),
            ('Get paid your way', 'Show your Cash App, Venmo, PayPal, Zelle or Square code at the chair. Tips and product sales are tracked with every visit.'),
            ('Remember every head', 'Notes for each client: the guard number, the line-up they like, a sensitive scalp. See every past visit and what they paid.'),
            ('Know what you made', 'Income, tips, expenses with receipt photos and a tax set-aside, by week, month or year. Booth rent goes in as an expense.'),
            ('Looks like a barbershop', 'Start with the Barber look: dark header, bold letters, your shop\'s name and colors. Your words too: cuts, not "services".'),
        ],
        faq=[('Does it work for a shop with more than one barber?', 'BookedUp is built for one person\'s book. Each barber can run their own copy on their own phone, with their own clients and money.'),
             ('Can clients book themselves?', 'Yes, with BookedUp Online ($7.77 a month): you get your own booking page to put in your Instagram bio, and new bookings land straight in your book.')],
    ),
    dict(
        slug='hair-stylists', menu='Hair stylists', who='hair stylists, booth renters and salon suite owners',
        title='Hair stylist booking app: BookedUp, $10 once with no monthly fee',
        h1='The appointment book made for hair stylists.',
        intro='Cuts, color and blowouts booked in seconds, reminders sent from your own number, and checkout with tips, all on your phone. Made for booth renters and salon suite owners.',
        shots=['Your month and today\'s clients', 'Color, cuts and blowouts on one timeline', 'Your services and prices'],
        cards=[
            ('Long color, short cuts, one timeline', 'A 15-minute day timeline shows a 2½-hour highlight next to a quick blowout. Tap to book, drag to move, pull to change the length.'),
            ('Texts from your own number', 'Confirmations and reminders filled in with the day, time and place. In English, Spanish, Portuguese, French or German, per client.'),
            ('Formulas and notes', 'Keep color formulas, allergies and what they liked last time on each client, with every past visit and what they paid.'),
            ('Checkout with tips', 'Show your Cash App, Venmo, PayPal, Zelle or Square code. Tips, retail products and totals are kept with each visit.'),
            ('Track your back bar', 'Log the color and product you use, get low-stock alerts and a resupply list grouped by supplier.'),
            ('Booth rent and taxes, handled', 'Income, expenses with receipt photos, mileage and a tax set-aside with quarterly reminders, ready for your tax preparer.'),
        ],
        faq=[('I rent a booth. Is this for me?', 'Yes. BookedUp is made for people who run their own chair: your book, your clients and your money stay yours, on your phone.'),
             ('Can clients book online?', 'Yes, with BookedUp Online ($7.77 a month): your own booking page where clients pick a service and a time that really is free.')],
    ),
    dict(
        slug='nail-techs', menu='Nail techs', who='nail techs and nail salons',
        title='Nail tech booking app: BookedUp, $10 once with no monthly fee',
        h1='The appointment book made for nail techs.',
        intro='Gels, acrylics, fills and pedicures booked in seconds, reminders sent from your own number, and checkout with tips and nail art, all on your phone.',
        shots=['Your month and today\'s sets', 'Full sets, fills and pedis on one timeline', 'Your services, add-ons and prices'],
        cards=[
            ('Sets, fills and add-ons', 'Book a full set with nail art added on, and the time and price add up for you. Fills, gels and pedis each keep their own length.'),
            ('Fill reminders that bring them back', 'Reminder texts go out from your own number, so clients reply to you, not a robot.'),
            ('Remember every set', 'Shape, length, color and allergies on each client, with every past visit and what they paid.'),
            ('Checkout with tips', 'Show your Cash App, Venmo, PayPal, Zelle or Square code. Tips and retail are kept with each visit.'),
            ('Know when to reorder', 'Track gel, acrylic and supplies, get low-stock alerts and a ready-made resupply list.'),
            ('Your money, clear', 'Income, tips, expenses with receipt photos and a tax set-aside, by month, quarter or year.'),
        ],
        faq=[('Can I add nail art or extras to a booking?', 'Yes. Set up add-ons like nail art or a French tip, and they add their time and price to the main service.'),
             ('Can clients book themselves?', 'Yes, with BookedUp Online ($7.77 a month): your own booking page for your Instagram or TikTok bio.')],
    ),
    dict(
        slug='lash-artists', menu='Lash artists', who='lash artists and brow pros',
        title='Lash artist booking app: BookedUp, $10 once with no monthly fee',
        h1='The appointment book made for lash artists.',
        intro='Full sets, fills and lifts booked in seconds, reminders sent from your own number, and checkout with tips, all on your phone. Made for lash artists and brow pros.',
        shots=['Your month and today\'s clients', 'Full sets, fills and brows on one timeline', 'Your services and prices'],
        cards=[
            ('Full sets and fills', 'Classic, volume and hybrid sets with their own lengths and prices. Rebook the next fill before they leave.'),
            ('Reminders from your own number', 'Clients get a text from the number they know, so they show up and reply to you.'),
            ('Lash maps and notes', 'Curl, length, mapping, glue sensitivities and patch tests on each client, with every past visit.'),
            ('Checkout with tips', 'Show your Cash App, Venmo, PayPal, Zelle or Square code. Tips and aftercare products are kept with each visit.'),
            ('Track lashes and glue', 'Log trays and supplies, get low-stock alerts and a resupply list grouped by supplier.'),
            ('Money and taxes', 'Income, expenses with receipt photos and a tax set-aside with quarterly reminders.'),
        ],
        faq=[('Does it do brows too?', 'Yes. Add lamination, tinting, waxing or anything else you offer, with your own lengths and prices.'),
             ('Can clients book online?', 'Yes, with BookedUp Online ($7.77 a month): your own booking page with only the times that are really free.')],
    ),
    dict(
        slug='tattoo-artists', menu='Tattoo artists', who='tattoo artists and piercers',
        title='Tattoo booking app: BookedUp, $10 once with no monthly fee',
        h1='The booking book made for tattoo artists.',
        intro='Consults, small pieces and full-day sessions booked in seconds, reminders sent from your own number, and checkout with tips, all on your phone. Made for tattoo artists and piercers.',
        shots=['Your month and today\'s sessions', 'Consults and sessions on one timeline', 'Your session types and prices'],
        cards=[
            ('Consults to full days', 'Book a 30-minute consult or a 7-hour session on the same timeline. Lengths and prices fill in, and you can change either.'),
            ('Session reminders', 'Reminder texts from your own number, so clients show up rested and on time, and reply to you directly.'),
            ('Notes for every client', 'Placement, sizing, ink allergies and aftercare notes on each client, with every session and what they paid.'),
            ('Checkout with tips', 'Show your Cash App, Venmo, PayPal, Zelle or Square code. Tips and aftercare products are kept with each visit.'),
            ('Track your supplies', 'Ink, needles and aftercare with low-stock alerts and a resupply list grouped by supplier.'),
            ('Looks like your studio', 'Start with the Ink look: dark, sharp and bold. Your own words too: sessions and bookings.'),
        ],
        faq=[('Can I take deposits?', 'Clients can send a deposit to the Cash App, Venmo, PayPal, Zelle or Square code BookedUp shows. BookedUp never handles card numbers itself.'),
             ('Does it work for piercers?', 'Yes. Add piercings, jewelry changes and anything else you offer, with your own lengths and prices.')],
    ),
    dict(
        slug='massage-therapists', menu='Massage therapists', who='massage therapists, estheticians and spas',
        title='Massage therapist booking app: BookedUp, $10 once with no monthly fee',
        h1='The appointment book made for massage therapists.',
        intro='Treatments booked in seconds, reminders sent from your own number, and checkout with tips, all on your phone. Made for massage therapists, estheticians and yoga teachers.',
        shots=['Your month and today\'s clients', 'Your day, hour by hour', 'Your treatments and prices'],
        cards=[
            ('Book treatments with breathing room', 'Swedish, deep tissue, hot stone: each with its own length and price, on a calm 15-minute day timeline.'),
            ('Gentle reminders', 'Reminder texts go out from your own number, in your client\'s language, during the hours you choose.'),
            ('Client notes that matter', 'Pressure, problem areas, injuries and allergies on each client, with every past visit.'),
            ('Checkout with tips', 'Show your Cash App, Venmo, PayPal, Zelle or Square code. Tips and retail are kept with each visit.'),
            ('Track oils and linens', 'Log supplies, get low-stock alerts and a ready-made resupply list.'),
            ('A calm look', 'Start with the Calm look: soft colors and quiet type. Your words too: treatments, not services.'),
        ],
        faq=[('Do I do mobile massage too?', 'BookedUp keeps mileage with your expenses, so drives to clients count at tax time.'),
             ('Can clients book online?', 'Yes, with BookedUp Online ($7.77 a month): your own booking page that only shows times you\'re really free.')],
    ),
    dict(
        slug='personal-trainers', menu='Personal trainers', who='personal trainers and coaches',
        title='Personal trainer scheduling app: BookedUp, $10 once with no monthly fee',
        h1='The session book made for personal trainers.',
        intro='1-on-1, partner and small-group sessions booked in seconds, reminders sent from your own number, and payment tracking, all on your phone. Made for personal trainers and coaches.',
        shots=['Your month and today\'s sessions', 'Early mornings to evening groups', 'Your session types and prices'],
        cards=[
            ('From 6 AM to evening groups', 'Book 1-on-1s, partner sessions and small groups on one timeline. Drag to move when a client\'s day changes.'),
            ('Reminders that keep them showing up', 'Session reminders go out from your own number, so clients reply to you, not an app.'),
            ('Goals and history', 'Injuries, goals and notes on each client, with every past session and what they paid.'),
            ('Payment tracking', 'Show your Cash App, Venmo, PayPal, Zelle or Square code, and see what\'s paid and what\'s still to come in.'),
            ('Gym fees and mileage', 'Expenses with receipt photos, mileage to clients\' homes and parks, and a tax set-aside.'),
            ('Built for coaches', 'Start with the Active look: bright and bold. Your words too: sessions and session types.'),
        ],
        faq=[('Can I run small groups?', 'Yes. Book a group session as one booking with its own length and price, and keep who came in the notes.'),
             ('Can clients book online?', 'Yes, with BookedUp Online ($7.77 a month): your own booking page with only your free times.')],
    ),
    dict(
        slug='dog-groomers', menu='Dog groomers', who='dog groomers and mobile grooming vans',
        title='Dog grooming booking app: BookedUp, $10 once with no monthly fee',
        h1='The appointment book made for dog groomers.',
        intro='Full grooms, baths and nail trims booked in seconds, reminders sent to pet parents from your own number, and checkout with tips. Made for groomers and mobile grooming vans.',
        shots=['Your month and today\'s pups', 'Full grooms and baths on one timeline', 'Your services and prices'],
        cards=[
            ('Book every pup fast', 'Full grooms, bath and tidy, nail trims and de-sheds, each with its own length and price. Tap a time and you\'re done.'),
            ('Texts to pet parents', 'Reminder texts from your own number, so pet parents know it\'s you and reply.'),
            ('Every dog\'s details', 'Breed, temperament, cut style, vaccines and "nervous with dryers" notes, right on the pet parent\'s card.'),
            ('Checkout with tips', 'Show your Cash App, Venmo, PayPal, Zelle or Square code. Tips and add-ons are kept with each visit.'),
            ('Mobile van ready', 'Mileage tracking for your expenses, plus shampoo and supply tracking with low-stock alerts.'),
            ('Pet parents, not "clients"', 'Start with the Paws look, and BookedUp calls your customers pet parents everywhere.'),
        ],
        faq=[('Can I note more than one dog per family?', 'Yes. Put each dog\'s name and needs in the notes, and name the service by the dog, like "Full Groom (Biscuit)".'),
             ('Can pet parents book online?', 'Yes, with BookedUp Online ($7.77 a month): your own booking page with only the times you\'re really free.')],
    ),
    dict(
        slug='house-cleaners', menu='House cleaners', who='house cleaners and home-service pros',
        title='House cleaning scheduling app: BookedUp, $10 once with no monthly fee',
        h1='The job book made for house cleaners.',
        intro='Standard, deep and move-out cleans scheduled in seconds, reminders sent from your own number, and payment and mileage tracking, all on your phone. Made for cleaners and home-service pros.',
        shots=['Your month and today\'s jobs', 'Your day, job by job', 'Your job types and prices'],
        cards=[
            ('Schedule jobs in seconds', 'Standard, deep and move-out cleans with their own lengths and prices. Free estimate visits too.'),
            ('Customers know you\'re coming', 'Reminder texts from your own number the day before, in each customer\'s language.'),
            ('Every home\'s details', 'Gate codes, pets, keys and special requests on each customer\'s card, with every past job.'),
            ('Get paid and track it', 'Show your Cash App, Venmo, PayPal, Zelle or Square code, and see what\'s paid and what\'s still to come in.'),
            ('Mileage and supplies', 'Mileage between jobs for your taxes, and cleaning supplies with low-stock alerts.'),
            ('Customers and jobs', 'Start with the Field look, and BookedUp uses your words: customers and jobs.'),
        ],
        faq=[('Does it work for lawn care, detailing or handymen?', 'Yes. The same tools fit any home-service job: set up your own job types, lengths and prices.'),
             ('Can customers book online?', 'Yes, with BookedUp Online ($7.77 a month): your own booking page where customers pick a job type and a free time.')],
    ),
    dict(
        slug='tutors', menu='Tutors', who='tutors and music teachers',
        title='Tutoring scheduling app: BookedUp, $10 once with no monthly fee',
        h1='The lesson book made for tutors.',
        intro='Lessons and test prep scheduled in seconds, reminders sent from your own number, and payment tracking, all on your phone. Made for tutors and music teachers.',
        shots=['Your month and today\'s students', 'Your afternoon and evening lessons', 'Your lesson types and prices'],
        cards=[
            ('After-school lessons, sorted', 'Book 30, 45 or 60-minute lessons and test prep. Drag to move a student when practice runs late.'),
            ('Reminders for families', 'Lesson reminders from your own number, so parents and students know it\'s you and reply.'),
            ('Progress notes', 'Grade, subjects, pieces they\'re working on and what to cover next time, on each student.'),
            ('Payment tracking', 'Show your Cash App, Venmo, PayPal, Zelle or Square code, and see what\'s paid and what\'s still to come in.'),
            ('Money and taxes', 'Income, expenses, mileage to students\' homes and a tax set-aside with quarterly reminders.'),
            ('Students and lessons', 'Start with the Studio look, and BookedUp uses your words: students and lessons.'),
        ],
        faq=[('Does it work for music, art or driving lessons?', 'Yes. Set up any lesson type with your own lengths and prices.'),
             ('Can families book online?', 'Yes, with BookedUp Online ($7.77 a month): your own booking page with only the times you\'re free.')],
    ),
]

E = html.escape

HEAD = '''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="color-scheme" content="light dark">
<link rel="canonical" href="https://paradoxdatasystems.com/bookedup/{slug}/">
<meta property="og:title" content="{h1}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="https://paradoxdatasystems.com/bookedup/media/trades/{slug}-1.jpg">
<link rel="icon" href="../../img/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../../style.css">
<script type="application/ld+json">{ld}</script>
</head>
<body class="bu">
<header class="top"><div class="wrap">
  <a class="brand" href="../../"><svg class="mark" viewBox="0 0 32 32" aria-hidden="true"><rect width="32" height="32" rx="8" fill="#1d2b53"/><path d="M8 24V8h9a6 6 0 0 1 0 12h-4" fill="none" stroke="#5cc3bd" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/><circle cx="8" cy="24" r="2.2" fill="#ffffff"/></svg><span>Paradox Data Systems</span></a>
  <nav class="nav" aria-label="Main"><a href="../../">Home</a><a href="../" aria-current="page">BookedUp</a><a href="../../support/">Support</a><a href="../../privacy/">Privacy</a></nav>
</div></header>
<main>
'''

STORE_JS = '''<script src="../stores.js"></script>
<script>
/* Store buttons: "Coming soon" until a link is filled in stores.js. On Google Play, this business's own
   store listing opens when its name is set in BOOKEDUP_PLAY_LISTINGS (stores.js). */
(function () {
  var s = window.BOOKEDUP_STORES || {}, l = window.BOOKEDUP_PLAY_LISTINGS || {}, trade = document.body.getAttribute('data-trade');
  document.querySelectorAll('.store').forEach(function (a) {
    var kind = a.getAttribute('data-store'), url = s[kind];
    if (url && kind === 'android' && l[trade]) url += '&listing=' + encodeURIComponent(l[trade]);
    if (url) { a.href = url; a.classList.add('live'); }
    else { a.setAttribute('aria-disabled', 'true'); a.addEventListener('click', function (e) { e.preventDefault(); }); }
  });
})();
</script>
'''


def store_buttons():
    return '''<div class="btns">
      <a class="store" data-store="android" href="../#get"><span class="store-small">Get it on</span><span class="store-big">Google Play</span><span class="soon">Coming soon</span></a>
      <a class="store" data-store="ios" href="../#get"><span class="store-small">Download on the</span><span class="store-big">App Store</span><span class="soon">Coming soon</span></a>
      <a class="btn ghost" href="https://app.paradoxdatasystems.com">Open the web app</a>
    </div>'''


def page(t):
    import json
    desc = f"BookedUp for {t['who']}: {t['intro']} $10 once, 7 days free."
    if len(desc) > 300:
        desc = desc[:297] + '...'
    faq_ld = {
        '@context': 'https://schema.org', '@type': 'FAQPage',
        'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in t['faq']],
    }
    out = HEAD.format(title=E(t['title']), desc=E(desc), slug=t['slug'], h1=E(t['h1']),
                      ld=json.dumps(faq_ld).replace('</', '<\\/'))
    out = out.replace('<body class="bu">', f'<body class="bu" data-trade="{t["slug"]}">')
    out += f'''
<div class="hero bu-hero"><div class="wrap app-hero">
  <img src="../media/icon-512.png" alt="BookedUp app icon" width="112" height="112" style="border-radius:26px">
  <div>
    <p class="eyebrow">BookedUp for {E(t['menu'].lower())}</p>
    <h1 style="margin-bottom:10px">{E(t['h1'])}</h1>
    <p class="lead" style="margin:0 0 10px">{E(t['intro'])}</p>
    <p class="bu-promise">$10 once. Try it free for 7 days, no card needed.</p>
    <div style="margin-top:18px">{store_buttons()}</div>
  </div>
</div></div>

<div class="shots" aria-label="Screens from the BookedUp app">
''' + ''.join(
        f'  <figure class="shot"><img src="../media/trades/{t["slug"]}-{i + 1}.jpg" alt="{E(c)}" loading="lazy" width="216" height="464"><figcaption>{E(c)}</figcaption></figure>\n'
        for i, c in enumerate(t['shots'])) + f'''</div>
<p class="wrap fine shots-note">Real screens from the app, with a made-up business and clients.</p>

<section class="soft"><div class="wrap">
  <h2>Made for the way you work</h2>
  <div class="grid" style="margin-top:18px">
''' + ''.join(f'    <div class="card"><h3>{E(h)}</h3><p>{E(p)}</p></div>\n' for h, p in t['cards']) + f'''  </div>
</div></section>

<section><div class="wrap">
  <p class="eyebrow">BookedUp Online</p>
  <h2>Let clients book while you work</h2>
  <div class="grid" style="margin-top:18px">
    <div class="card"><h3>Your own booking page</h3><p>Put the link in your bio. Clients pick a time that really is free, and it lands in your book.</p></div>
    <div class="card"><h3>Automatic texts, no texting fees</h3><p>Confirmations and reminders go out by themselves from your own phone. <a href="../#texting">How it works</a></p></div>
    <div class="card"><h3>Your book everywhere</h3><p>Your records on a second phone or a computer, kept in step with your phone.</p></div>
  </div>
</div></section>

<section class="soft"><div class="wrap">
  <h2>Price</h2>
  <div class="plans">
    <div class="plan">
      <h3>BookedUp</h3>
      <p class="price">$10 <span>once</span></p>
      <ul class="ticks"><li>Free for 7 days. No card, no sign-up.</li><li>Then $10 once and it&rsquo;s yours. No monthly fee for the app.</li><li>Comes with a free month of BookedUp Online.</li></ul>
    </div>
    <div class="plan best">
      <p class="pill">Best value</p>
      <h3>BookedUp Online</h3>
      <p class="price">$7.77 <span>a month</span></p>
      <p class="versus">Many big-name booking apps charge $20 to $35 a month for one person. <a href="../#price">See the comparison</a></p>
      <ul class="ticks"><li>Your own booking page, open 24/7.</li><li>Automatic texts from your own phone and email reminders.</li></ul>
    </div>
  </div>
  <p class="paid"><strong>You choose how you get paid.</strong> Cash App, Venmo, PayPal, Zelle, Square or cash: money goes straight to you, and BookedUp never takes a cut. <span>Your payment app may charge its own fee.</span></p>
  <p class="fine">$7.77 a month on Google Play, $7.79 on the App Store. US prices. BookedUp Online renews monthly until you cancel. <a href="../../terms/#buying">How billing works</a></p>
</div></section>

<section><div class="wrap">
  <h2>Questions</h2>
''' + ''.join(f'  <h3>{E(q)}</h3>\n  <p>{E(a)}</p>\n' for q, a in t['faq']) + f'''  <h3>Is my clients&rsquo; information private?</h3>
  <p>Without BookedUp Online, everything stays on your phone: no sign-up, no ads, no tracking. <a href="../../privacy/">Privacy policy</a></p>
  <p style="margin-top:22px">Made by a small family business in Texas. <a href="../#story">Our story</a> &middot; <a href="../">Everything BookedUp does</a></p>
  <div style="margin-top:22px">{store_buttons()}</div>
</div></section>

<section class="soft"><div class="wrap">
  <h2>BookedUp is also made for</h2>
  <p class="trades">''' + ' &middot; '.join(
        f'<a href="../{o["slug"]}/">{E(o["menu"])}</a>' for o in TRADES if o['slug'] != t['slug']) + '''</p>
</div></section>

</main>
<footer><div class="wrap">
  <span>&copy; 2026 Paradox Data Systems LLC &middot; Texas, USA</span>
  <span><a href="../../privacy/">Privacy</a> &middot; <a href="../../terms/">Terms</a> &middot; <a href="../../support/">Support</a> &middot; <a href="mailto:info@paradoxdatasystems.com">info@paradoxdatasystems.com</a></span>
</div></footer>
''' + STORE_JS + '''</body>
</html>
'''
    return out


def sitemap():
    urls = ['', 'bookedup/', 'bookedup/iphone-texts/', 'support/', 'privacy/', 'terms/'] + [f"bookedup/{t['slug']}/" for t in TRADES]
    return ('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
            + ''.join(f'  <url><loc>https://paradoxdatasystems.com/{u}</loc></url>\n' for u in urls) + '</urlset>\n')


if __name__ == '__main__':
    for t in TRADES:
        d = os.path.join(ROOT, 'bookedup', t['slug'])
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, 'index.html'), 'w', encoding='utf-8') as f:
            f.write(page(t))
    with open(os.path.join(ROOT, 'sitemap.xml'), 'w', encoding='utf-8') as f:
        f.write(sitemap())
    print('built', len(TRADES), 'pages')
