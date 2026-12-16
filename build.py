"""Builds the pages of edmmaboat00.github.io (shared header + footer). Run: py -3 build.py"""
from pathlib import Path

DIR = Path(__file__).parent
NAME = 'Emmanuel Boateng'
EMAIL = 'emmaboat45@gmail.com'
PHONE, PHONE_TEL = '+233 24 947 6705', '+233249476705'
ADDRESS = 'Market Street, New Abirem, Eastern Region, Ghana'
SUPPORT = 'https://eboatapps.com/support/'
POLICIES = 'https://eboatapps.com/policies/'
UPDATED = '3 December 2026'

NAV = [('index.html', 'Extensions'), ('index.html#support', 'Pricing'), ('contact.html', 'Contact'),
       ('terms.html', 'Terms'), ('refunds.html', 'Refunds'), ('privacy.html', 'Privacy')]

def page(file, title, desc, body, current=None):
    cur = ' aria-current="page"'
    nav = ''.join(f'<a href="{h}"{cur if h == current else ""}>{t}</a>' for h, t in NAV)
    html = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'%3E%3Ctext y='.9em' font-size='90'%3E%F0%9F%A7%A9%3C/text%3E%3C/svg%3E">
<link rel="stylesheet" href="style.css">
</head>
<body>
<header class="top"><div class="wrap">
  <a class="brand" href="index.html"><span class="mark" aria-hidden="true">🧩</span>{NAME}</a>
  <nav aria-label="Main">{nav}</nav>
</div></header>
<main class="wrap">
{body}
</main>
<footer><div class="wrap">
  <div>
    <p><b>{NAME}</b> · free browser extensions</p>
    <p>{ADDRESS}</p>
    <p><a href="mailto:{EMAIL}">{EMAIL}</a> · <a href="tel:{PHONE_TEL}">{PHONE}</a></p>
    <p>© 2026 {NAME}. Payments are processed securely by Paystack.</p>
  </div>
  <div class="flinks">
    <a href="contact.html">Contact</a><a href="terms.html">Terms of Service</a>
    <a href="refunds.html">Refund Policy</a><a href="privacy.html">Privacy Policy</a>
    <a href="{SUPPORT}">Buy me a coffee</a>
  </div>
</div></footer>
</body>
</html>
'''
    (DIR / file).write_text(html, encoding='utf-8', newline='\n')
    print('wrote', file)

CWS = 'https://chromewebstore.google.com/detail/'
EDGE = 'https://microsoftedge.microsoft.com/addons/detail/'
AMO = 'https://addons.mozilla.org/firefox/addon/'
EXTENSIONS = [
    ('Text to Speech – Read Aloud', 'Reads web pages, PDFs and documents aloud with natural voices, highlighting each word as it goes.',
     CWS + 'poiepjokokekmjlkfgbifinocpjfeblf', EDGE + 'gcgpcnolgpikmnlinmhpkngiackeomid', AMO + 'text-to-speech-read-aloud/', 'text-to-speech-read-aloud/'),
    ('Web to PDF', 'Saves any web page as a clean PDF: remove parts, add headers and watermarks, or merge several tabs.',
     CWS + 'dednnoebaiiepgbdmlfahcffecgdddcb', EDGE + 'apiefpgneofffhhncejofebnngjngkin', AMO + 'web-to-pdf/',
     'https://gist.github.com/edmmaboat00/6c148603a07f2c662687dd4a0404b3b7'),
    ('PDF Editor Studio', 'A full PDF editor in your browser: edit text, annotate, sign, merge, split and convert to Word. Nothing is uploaded.',
     CWS + 'gidppmhpnolhinjenimkjmflnjlapmjj', EDGE + 'kombggnjpejokcpkfljdapifpjappfkk', AMO + 'pdf-editor-studio/', 'pdf-studio/'),
    ('X / Twitter – Bulk Delete', 'Deletes old posts, replies, reposts and likes on X in bulk, with filters. Runs only in your browser.',
     CWS + 'flfpfdoiklclbakjaljihaomgnfhijkg', EDGE + 'pbfghnjgblncefeckbfjpocjgicjlmdk', AMO + 'xweep-bulk-delete/',
     'https://docs.google.com/document/d/1KlUEYNK7YTF87uyrzff1NbBpkX0GbJcis7rzHZfh6Zk/edit?usp=sharing'),
    ('Video Downloader', 'Finds the videos on the page you are watching and saves the ones you are allowed to download.',
     CWS + 'cmiahgoaknpnckaeahglickafgmdebbg', EDGE + 'ionhjkfmonmjgiifhmhafllmnfnkneaa', AMO + 'all-video-downloader/', 'video-downloader/'),
    ('YouTube Video Toolkit', 'Speed, quality, volume boost, loops and cinema mode for YouTube, plus video summaries and transcripts.',
     CWS + 'mdlnidklmmcalkcppenoggigcijfdjaf', EDGE + 'lpjobihachoaollhnamlchjgfeecfmop', AMO + 'youtube-video-toolkit/', 'youtube-video-toolkit/'),
    ('Google Photos Bulk Delete', 'Cleans up Google Photos in bulk: photos, albums and trash. Everything runs privately in your browser.',
     None, EDGE + 'jfkebiifmlokmmnnonfkpikahcobnkfn', AMO + 'gphotos-delete-google-photos/', 'gphotos-sweeper/'),
    ('Note Pro', "A notepad in your browser's side panel. Notes stay on your own device: no account, no server.",
     None, EDGE + 'emknjmcjphcglidfmobnbhlinjlchjbd', AMO + 'note-pro/', 'note-pro/'),
    ('WhatsApp CRM Pro', 'Turns WhatsApp Web into a simple sales CRM: leads, notes and follow-up reminders.',
     None, EDGE + 'ojldoiohljjlmmigdobpgmfmnghbadab', AMO + 'whatsapp-crm-pro/', 'whatsapp-crm-pro/'),
    ('Ghana Salary Calculator', 'Estimates Ghana net pay: overtime, SSNIT and pension, graduated PAYE and retro adjustments.',
     None, EDGE + 'aghnccfhjlcphpnkcckimpfhbjloddid', AMO + 'salary-calculator/', 'salary-calculator/'),   # Chrome item is an unpublished draft
    ('Photo Editor Pro', 'Edit photos right in your browser: crop, adjust, filters, text, object selection and background removal. Images never leave your device.',
     None, EDGE + 'bpepjilbeaioboifhhnpfimmdkkikgli', AMO + 'photo-editor-pro-local/', 'photo-editor-pro/'),
    ('CaptureFlow: Screen Recorder & Video Editor', 'Records your screen, tab or camera and edits the video in your browser: trim, captions, sound clean-up and MP4 or MP3 export.',
     None, EDGE + 'jclppojaamhnlebinabfbfnkjapnjmfl', AMO + 'captureflow-screen-recorder/', 'captureflow/'),
]

ICONS = ['read-aloud', 'web-to-pdf-v2', 'pdf-editor-studio', 'x-bulk-delete', 'video-downloader', 'youtube-toolkit', 'gphotos',
         'note-pro', 'whatsapp-crm', 'salary', 'photo-editor-pro', 'captureflow']   # icons/<name>.png, same order as EXTENSIONS

def ext_card(icon, name, desc, cws, edge, amo, pp):
    links = []
    if cws: links.append(f'<a href="{cws}">Chrome</a>')
    if edge: links.append(f'<a href="{edge}">Edge</a>')
    if amo: links.append(f'<a href="{amo}">Firefox</a>')
    if pp: links.append(f'<a class="pp" href="{pp if pp.startswith("http") else POLICIES + pp}">Privacy</a>')
    return (f'''  <article class="card"><div class="head"><img src="icons/{icon}.png" alt="" width="48" height="48">'''
            f'''<h3>{name}</h3></div><p>{desc}</p><div class="links">{''.join(links)}</div></article>''')

CONTACT_BOXES = f'''<div class="contact">
    <div class="box"><b>Email</b><a href="mailto:{EMAIL}">{EMAIL}</a></div>
    <div class="box"><b>Phone</b><a href="tel:{PHONE_TEL}">{PHONE}</a></div>
    <div class="box"><b>Address</b><span>{ADDRESS}</span></div>
  </div>'''

home = f'''<section class="hero">
  <h1>Free browser extensions for Chrome, Edge and Firefox</h1>
  <p>I'm {NAME}, an independent software developer in New Abirem, Ghana. I build and maintain
  browser extensions that are free to use, with no ads and no tracking.</p>
  <ul class="facts"><li>12 published extensions</li><li>Chrome Web Store · Edge Add-ons · Firefox Add-ons</li><li>Free, no account needed</li></ul>
</section>

<section id="extensions">
  <h2>Extensions</h2>
  <p class="lead">Install them free from the official stores. Each one has its own privacy policy.</p>
  <div class="grid">
{chr(10).join(ext_card(i, *e) for i, e in zip(ICONS, EXTENSIONS))}
  </div>
</section>

<section id="support">
  <h2>Pricing</h2>
  <p class="lead">Every extension is <b>free</b>, and nothing is locked behind a payment. If an extension helps you,
  you can choose to buy me a coffee. It is a voluntary, one-time payment in Ghana cedis (GHS):</p>
  <div class="prices">
    <div class="price"><span class="amt">GH₵ 35</span><span class="usd">about $3</span><span class="what">☕ A coffee</span></div>
    <div class="price featured"><span class="amt">GH₵ 60</span><span class="usd">about $5</span><span class="what">💛 Two coffees</span></div>
    <div class="price"><span class="amt">GH₵ 120</span><span class="usd">about $10</span><span class="what">🎁 Big thanks</span></div>
    <div class="price"><span class="amt">Any</span><span class="usd">you choose</span><span class="what">✏️ Other amount</span></div>
  </div>
  <p><a class="btn" href="{SUPPORT}">☕ Buy me a coffee</a></p>
  <p class="small">Pay by Visa, Mastercard or Mobile Money (MTN, Telecel, AirtelTigo) on Paystack's secure checkout.
  No account needed. Paystack emails your receipt right away; there is nothing to ship.
  See the <a href="terms.html">Terms of Service</a> and <a href="refunds.html">Refund Policy</a>.</p>
</section>

<section id="contact">
  <h2>Contact</h2>
  <p class="lead">Questions, bug reports or payment help: I reply within 2 working days.</p>
  {CONTACT_BOXES}
</section>
'''
page('index.html', f'{NAME} · Free browser extensions',
     'Free browser extensions for Chrome, Edge and Firefox by Emmanuel Boateng, Ghana. No ads, no tracking.', home, 'index.html')

contact = f'''<div class="doc">
  <h1>Contact</h1>
  <p class="updated">{NAME} · independent software developer</p>
  <p>For questions about an extension, a bug report, a feature request or help with a payment, contact me by
  email or phone. I reply within 2 working days (Monday to Friday, Ghana time, GMT).</p>
  {CONTACT_BOXES}
  <h2>Payment questions</h2>
  <p>For a refund or a problem with a payment, include the payment reference from your Paystack receipt.
  See the <a href="refunds.html">Refund Policy</a>.</p>
</div>'''
page('contact.html', f'Contact · {NAME}', 'How to contact Emmanuel Boateng about the extensions or a payment.', contact, 'contact.html')

terms = f'''<div class="doc">
  <h1>Terms of Service</h1>
  <p class="updated">Last updated: {UPDATED}</p>
  <p>These terms apply to this website, to the browser extensions published by {NAME} ("I", "me") and to
  voluntary support payments ("Buy me a coffee"). By using them you agree to these terms.</p>

  <h2>1. Who I am</h2>
  <p>{NAME}, an independent software developer, {ADDRESS}.
  Email <a href="mailto:{EMAIL}">{EMAIL}</a>, phone <a href="tel:{PHONE_TEL}">{PHONE}</a>.</p>

  <h2>2. The extensions</h2>
  <ul>
    <li>The extensions are free. They are installed from the Chrome Web Store, Microsoft Edge Add-ons or Firefox Add-ons,
    and those stores' own terms also apply.</li>
    <li>They are provided "as is", without any warranty. I fix problems when I can, but I can't promise that an extension
    will always work with every website.</li>
    <li>You are responsible for using them lawfully: for example, download only videos and content you have the right
    to save, and follow the rules of the websites you use them on.</li>
    <li>How each extension handles data is described in its <a href="{POLICIES}">privacy policy</a>.</li>
  </ul>

  <h2>3. Voluntary support payments</h2>
  <ul>
    <li>Support payments are optional, one-time gifts to support my work. You don't receive any product, service,
    perk or access in return, and every extension stays free whether or not you pay.</li>
    <li>Amounts are shown in Ghana cedis (GHS): GH₵ 35, GH₵ 60, GH₵ 120, or an amount you choose. If your card is in another
    currency, your bank converts it and may add a fee.</li>
    <li>Payments are processed by Paystack (Visa, Mastercard and Mobile Money). I never see or store your card or Mobile
    Money details. Paystack's own terms apply to the payment.</li>
    <li>Delivery: there is nothing to ship. Paystack emails your receipt as soon as the payment succeeds.</li>
    <li>Refunds are covered by the <a href="refunds.html">Refund Policy</a>.</li>
  </ul>

  <h2>4. Liability</h2>
  <p>To the extent the law allows, I am not liable for any loss caused by using the extensions or this website.
  Nothing in these terms limits rights you have under the law of Ghana.</p>

  <h2>5. Changes</h2>
  <p>I may update these terms. The date at the top shows the latest version. Payments made before a change follow
  the terms in force on the day of payment.</p>

  <h2>6. Governing law</h2>
  <p>These terms are governed by the laws of the Republic of Ghana.</p>

  <h2>7. Contact</h2>
  <p>Questions about these terms: <a href="mailto:{EMAIL}">{EMAIL}</a> or <a href="tel:{PHONE_TEL}">{PHONE}</a>.</p>
</div>'''
page('terms.html', f'Terms of Service · {NAME}', 'Terms of Service for the extensions and voluntary support payments.', terms, 'terms.html')

refunds = f'''<div class="doc">
  <h1>Refund Policy</h1>
  <p class="updated">Last updated: {UPDATED}</p>
  <p>Support payments ("Buy me a coffee") are voluntary gifts, and the extensions are free. Even so, if something went
  wrong with a payment, I will put it right.</p>

  <h2>When you can get a refund</h2>
  <ul>
    <li>You paid by mistake, paid twice, or paid the wrong amount.</li>
    <li>You changed your mind: ask within 14 days of the payment.</li>
    <li>A payment was made from your card or Mobile Money wallet without your permission: contact me straight away.</li>
  </ul>

  <h2>How to ask for a refund</h2>
  <p>Email <a href="mailto:{EMAIL}">{EMAIL}</a> or call <a href="tel:{PHONE_TEL}">{PHONE}</a> with:</p>
  <ul>
    <li>the payment reference from your Paystack receipt (or the date and amount), and</li>
    <li>the email address you used at checkout.</li>
  </ul>

  <h2>How refunds are paid</h2>
  <ul>
    <li>I reply within 2 working days and process approved refunds through Paystack within 5 working days.</li>
    <li>The money goes back to the card or Mobile Money wallet you paid with, in full, in Ghana cedis.</li>
    <li>Card refunds can take 5 to 10 working days to appear, depending on your bank. Mobile Money refunds are usually faster.</li>
  </ul>

  <h2>After 14 days</h2>
  <p>Requests made more than 14 days after a payment are refunded only for mistakes, duplicate payments or payments
  you did not authorise, or where the law requires it.</p>
</div>'''
page('refunds.html', f'Refund Policy · {NAME}', 'Refund policy for voluntary support payments.', refunds, 'refunds.html')

privacy = f'''<div class="doc">
  <h1>Privacy Policy</h1>
  <p class="updated">Last updated: {UPDATED}</p>
  <p>This policy covers this website and support payments. Each extension has its own privacy policy, listed on the
  <a href="{POLICIES}">extension privacy policies</a> page.</p>

  <h2>This website</h2>
  <p>The website has no ads, no analytics and no cookies. It is hosted on GitHub Pages; GitHub may keep basic
  technical logs, such as IP addresses, for security.</p>

  <h2>Payments</h2>
  <ul>
    <li>Payments are processed by Paystack. You enter your card or Mobile Money details on Paystack's checkout, never on
    this website, and I never see them.</li>
    <li>From Paystack I receive your name (if you give it), email address, the amount, the date and the payment reference.</li>
    <li>I use these only to keep records, answer your questions and process refunds. I never sell or share them,
    except where the law requires it.</li>
    <li>Paystack's own privacy policy applies to the data you give Paystack.</li>
  </ul>

  <h2>Email and phone</h2>
  <p>If you contact me, I keep your message only as long as needed to help you.</p>

  <h2>Your rights</h2>
  <p>You can ask to see or delete the information I hold about you: email <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
</div>'''
page('privacy.html', f'Privacy Policy · {NAME}', 'Privacy policy for this website and support payments.', privacy, 'privacy.html')
