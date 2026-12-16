#!/usr/bin/env python3
"""Generate the static sub-pages (privacy, terms, support, guide, attribution) with a shared shell."""
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
EFFECTIVE = "17 December 2026"
EMAIL = "codedesigndev@gmail.com"

SHELL = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title} — Eons</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#04090e">
<link rel="icon" href="../assets/icon.png">
<link rel="stylesheet" href="../assets/site.css">
</head>
<body>
<nav class="top">
  <div class="wrap">
    <a class="brand" href="../"><img src="../assets/icon.png" alt="">Eons</a>
    <div class="links">
      <a href="../guide/">Guide</a>
      <a href="../support/">Support</a>
      <a href="../privacy/">Privacy</a>
    </div>
  </div>
</nav>
<main class="doc">
{body}
</main>
<footer>
  <div class="wrap">
    <span>© 2026 Tai Pham</span>
    <div class="links">
      <a href="../">Home</a><a href="../guide/">User guide</a><a href="../support/">Support</a>
      <a href="../privacy/">Privacy</a><a href="../terms/">Terms</a><a href="../attribution/">Credits</a>
    </div>
  </div>
</footer>
</body>
</html>
"""

PRIVACY = f"""
<h1>Privacy Policy</h1>
<p class="meta">Effective {EFFECTIVE} · Eons for iPhone and iPad</p>
<p>Eons – Earth History 3D ("the app") is developed by Tai Pham ("we"). The app works without an account. This policy explains what data is involved and why.</p>
<div class="card">
<h2 style="margin-top:0">Summary</h2>
<ul>
<li>No account, no sign-in. The app never asks for your name or email.</li>
<li>Your settings and progress stay on your device.</li>
<li>The free version shows ads from Google AdMob. Personalised ads are shown only with your consent where the law requires it. Any purchase removes all ads.</li>
<li>Anonymous crash reports and basic usage statistics help us fix bugs (Firebase Crashlytics and Analytics, no advertising use).</li>
<li>Purchases are processed by Apple. We never see your payment details.</li>
</ul>
</div>

<h2>1. Data stored on your device</h2>
<p>Preferences (graphics quality, map layers, app icon, tips you have already seen, the last version you opened) are stored in the app's private storage on your device. They are included in your device backups according to your settings. We cannot access them. Deleting the app deletes them.</p>

<h2>2. Advertising (free version only)</h2>
<p>The free version uses Google AdMob to show banners in lists and, at most every few minutes, a skippable full-screen ad after a finished action such as a time-travel jump, and never while the globe is moving. Google may collect your device's advertising identifier (IDFA), IP address, approximate location derived from it, device type and ad interactions to serve, limit, measure and — if you allow it — personalise ads. Ads are restricted to general-audience content.</p>
<p><b>Consent.</b> In the EEA, the UK and Switzerland we use Google's User Messaging Platform to ask for your consent. You can change your choice at any time in Settings → Ad privacy choices.</p>
<p><b>App Tracking Transparency.</b> iOS asks your permission before the advertising identifier can be used. If you decline, only non-personalised ads are shown.</p>
<p>See <a href="https://policies.google.com/technologies/partner-sites">how Google uses information from apps that use its services</a>. After you buy Pro, the ad SDK is not started.</p>

<h2>3. Crash reports and statistics</h2>
<p>We use Google Firebase Crashlytics and Firebase Analytics (project hosted by Google) to receive crash reports and anonymous events such as "journey opened" or "paywall shown". These include device model, OS version, app version, a random installation identifier and the stack trace of a crash. They are not linked to your identity, not used for advertising and kept for up to 90 days (crash reports) or 14 months (statistics). See <a href="https://firebase.google.com/support/privacy">Firebase privacy information</a>.</p>

<h2>4. Purchases</h2>
<p>Pro Lifetime and the Pro Yearly subscription are handled by Apple through the App Store. Apple tells the app which purchases are active; we do not receive your name, Apple Account or payment information. See <a href="https://www.apple.com/legal/privacy/">Apple's Privacy Policy</a>.</p>

<h2>5. No location or network data</h2>
<p>The globe, maps and all content are bundled with the app. The app does not use your location and does not need an internet connection, except for ads and crash reports described above.</p>

<h2>6. Contacting us</h2>
<p>If you email us, we receive your email address and what you write, and use it only to reply. We delete support emails when they are no longer needed.</p>

<h2>7. Children</h2>
<p>The app is suitable for all ages but is not directed at children under 13, and we do not knowingly collect personal information from children. Ads are limited to general-audience content.</p>

<h2>8. Your rights</h2>
<p>Depending on where you live (for example under the GDPR, UK GDPR, CCPA/CPRA or the Australian Privacy Act) you may have the right to access, correct or delete personal data and to object to processing. We hold almost no personal data; most requests are fulfilled by deleting the app or changing your ad choices. For anything else, email us. We do not sell or share personal information for cross-context behavioural advertising beyond what you consent to in the ad prompt.</p>

<h2>9. Changes</h2>
<p>If this policy changes we will update this page and the effective date above.</p>

<h2>Contact</h2>
<p>Tai Pham — <a href="mailto:{EMAIL}">{EMAIL}</a></p>
"""

TERMS = f"""
<h1>Terms of Use</h1>
<p class="meta">Effective {EFFECTIVE}</p>
<p>Eons is licensed to you under Apple's <a href="https://www.apple.com/legal/internet-services/itunes/dev/stdeula/">Standard Licensed Application End User License Agreement</a>, together with these terms.</p>
<h2>Purchases</h2>
<ul>
<li><b>Pro Lifetime</b> ($9.99) is a one-time purchase. Prices are shown in your local currency in the app and may vary by country.</li>
<li><b>Pro Yearly</b> ($7.99 per year) is an auto-renewable subscription, with a 7-day free trial for eligible new subscribers. Payment is charged to your Apple Account when you confirm the purchase (or when the trial ends). It renews automatically unless cancelled at least 24 hours before the end of the current period. Your account is charged for renewal within 24 hours before the end of the period. Manage or cancel the subscription in your App Store account settings. Any unused part of a free trial is forfeited when you buy a subscription.</li>
<li>Purchases can be restored on any device signed in with the same Apple Account (Settings → Restore purchases) and are shared with Family Sharing.</li>
<li>Refunds are handled by Apple at <a href="https://reportaproblem.apple.com">reportaproblem.apple.com</a>.</li>
<li>Content that is free in version 1.0 remains free in later versions.</li>
</ul>
<h2>Educational content</h2>
<p>Eons shows reconstructions of the past. Ancient geography, dates, borders, front lines and figures are based on published sources cited in the app, simplified for display, and some are debated or partly legendary (the app labels these). Animals, people and buildings are drawn larger than life. Sea-level scenarios are illustrations, not flood forecasts. The app is for education and entertainment.</p>
<h2>Contact</h2>
<p><a href="mailto:{EMAIL}">{EMAIL}</a></p>
"""

SUPPORT = f"""
<h1>Support</h1>
<p>We usually answer within 48 hours. Write to <a href="mailto:{EMAIL}?subject=Eons%20support">{EMAIL}</a> and include your device model and iOS version.</p>
<h2>Purchases</h2>
<details><summary>I bought Pro but it isn't unlocked</summary><p>Open Settings → Restore purchases while signed in with the Apple Account you used to buy. If you are in a Family Sharing group, make sure purchase sharing is on. If it still doesn't unlock, email us — we will fix it.</p></details>
<details><summary>How do I cancel Pro Yearly?</summary><p>Settings in the app → Manage subscription, or iPhone Settings → your name → Subscriptions. Cancel at least 24 hours before the renewal date.</p></details>
<details><summary>Can I get a refund?</summary><p>Refunds are handled by Apple at <a href="https://reportaproblem.apple.com">reportaproblem.apple.com</a>.</p></details>
<details><summary>I have a promo code</summary><p>Settings → Redeem code, or the App Store app → your account → Redeem Gift Card or Code.</p></details>
<h2>Performance</h2>
<details><summary>The app is slow or my phone gets warm</summary><p>Settings → Graphics quality → Battery saver, or turn off clouds and some map layers.</p></details>
<details><summary>I think a date or fact is wrong</summary><p>Thank you! Email us with the item and a source; we review every report and fix content in updates.</p></details>
<details><summary>Why are the animals so big?</summary><p>So you can see them from orbit. They are drawn far larger than life (not to scale); their real size is in the facts sheet.</p></details>
<h2>Using the app</h2>
<p>See the <a href="../guide/">user guide</a>. In the app you can also replay all tips from Settings → Show tips again.</p>
<h2>Ads and privacy</h2>
<details><summary>How do I change my ad consent?</summary><p>Settings → Ad privacy choices (shown where consent applies). See the <a href="../privacy/">privacy policy</a>.</p></details>
"""

GUIDE_ITEMS = [
    ("Globe", "Drag with one finger to spin the Earth and flick to keep it turning. Pinch to zoom from orbit down to about 50 km; below 4,000 km the camera tilts so you see mountains, cities and herds from the side. Double-tap to zoom a step. Tap a label to read its facts. Journeys at the bottom take you to famous moments in one tap."),
    ("Time Machine", "Drag the timeline. It spans 13.8 billion years: deep time is compressed and recent history stretched out. The coloured bands are eons, eras and periods. Press play and pick a speed: ×100 means 100 years pass every second; ×1M shows continents drifting. The calendar button jumps to any year (type -1000 for 1000 BCE) or to famous moments."),
    ("Sea Level lab", "Drag the slider from −200 m to +80 m. Coastlines are computed from NOAA seafloor data; land that surfaces is tinted and today's coastline stays outlined. Land bridges light up as they open. Tap Walk from A to B (Pro), then tap two places: Eons finds a dry-land route around mountains and ice and tells you the distance and days on foot."),
    ("Ice Age lab", "Choose how much ice is on land, from none to a deep freeze. Ice sheets grow where they really grew in the last ice age (Canada, Scandinavia, the Alps) and the sea falls to match."),
    ("Tectonics", "Scrub 540 million years of plate motion or fast-forward with ×1M. Turn on Mountains to see high ranges glow red and ocean trenches blue; watch the Himalaya appear as India meets Asia."),
    ("Library", "Every species, civilization, war, route, event and era, searchable. Each entry shows its sources and whether it is well established, debated or part legend. Show on the globe travels there in time and space."),
    ("Settings", "Change the app icon (all plans), graphics quality, labels and clouds. Restore purchases, redeem codes and replay tips."),
]

GUIDE = "<h1>User guide</h1><p>Every screen also shows animated tips the first time you open it.</p>" + "".join(
    f'<div class="card" style="margin:16px 0"><h2 style="margin-top:0">{t}</h2><p>{d}</p></div>' for t, d in GUIDE_ITEMS
)

ATTRIBUTION = """
<h1>Credits</h1>
<h2>Data</h2>
<ul>
<li>Present-day relief and ice: ETOPO1 Global Relief Model, NOAA National Centers for Environmental Information (public domain). doi:10.7289/V5C8276M</li>
<li>Paleogeography 0–540 Ma: Scotese, C.R. &amp; Wright, N. (2018) PALEOMAP Paleodigital Elevation Models, EarthByte, <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>. Resampled.</li>
<li>Fossil-site reconstruction: GPlates Web Service and the PALEOMAP rotation model, EarthByte Group, University of Sydney.</li>
<li>Land colour: NASA Blue Marble (Reto Stöckli, NASA Earth Observatory), public domain. Resized.</li>
<li>Sea level of the last 800,000 years: after Spratt &amp; Lisiecki (2016), Climate of the Past 12.</li>
<li>Ice-sheet extents: after Ehlers &amp; Gibbard (2011) and Dalton et al. (2020), simplified.</li>
<li>Geologic time scale: International Commission on Stratigraphy, International Chronostratigraphic Chart.</li>
<li>Species, civilizations, wars, routes and events: written for Eons; each entry cites its sources in the app.</li>
</ul>
<h2>Visuals</h2>
<p>All animals, people, buildings, ships and armies are procedural low-poly models made for Eons and shown larger than life.</p>
<h2>Software</h2>
<ul>
<li>Rendering: <a href="https://wgpu.rs">wgpu</a> (MIT / Apache-2.0), glam, naga.</li>
<li>Bindings: Mozilla UniFFI (MPL-2.0).</li>
<li>Google Mobile Ads SDK, User Messaging Platform, Firebase Crashlytics and Analytics.</li>
</ul>
"""

PAGES = {
    "privacy": ("Privacy Policy", "How Eons handles data.", PRIVACY),
    "terms": ("Terms of Use", "Terms of use and purchases.", TERMS),
    "support": ("Support", "Help with Eons.", SUPPORT),
    "guide": ("User guide", "How to use Eons.", GUIDE),
    "attribution": ("Credits", "Image and data credits.", ATTRIBUTION),
}

for slug, (title, desc, body) in PAGES.items():
    d = ROOT / slug
    d.mkdir(exist_ok=True)
    (d / "index.html").write_text(SHELL.format(title=title, desc=desc, body=body), encoding="utf-8")
    print("wrote", d / "index.html")
