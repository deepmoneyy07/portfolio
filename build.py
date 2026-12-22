#!/usr/bin/env python3
"""Generates both portfolio pages from one set of content.
  index.html          playful / motion version
  minimal/index.html  minimal version
Edit the DATA below, run `python3 build.py`, commit, push."""
import os

LI = "https://www.linkedin.com/feed/update/urn:li:activity:"
EMAIL = "deepmonibarman07@gmail.com"
LINKEDIN = "https://www.linkedin.com/in/deepmanibarman"

NUMBERS = [  # (count, prefix, suffix, label)
    (500, "", "K+", "organic impressions since 2024"),
    (72, "", "K+", "clicks to site &amp; content"),
    (16, "", "%", "average engagement rate in 2026"),
    (34, "", "K", "organic video views in 2026"),
    (66, "", "%", "engagement on my best post"),
    (30, "~", "%", "less reliance on design, thanks to AI workflows"),
]
NUMBERS_NOTE = "Organic LinkedIn content I published for my employer's company page, Apr 2024 – Dec 2026. Rounded."

WORK = [  # featured video pieces (published)
    dict(video="missions-game", accent="#C6F432", tag="Year-end carousel · AI video",
         title="“5 Missions before 2027”",
         text="Took a viral game-style format and turned it into five recognition “missions” for HR leaders — AI-generated clips, overlays and a countdown hook.",
         result="40% engagement", post="7533770075443728384"),
    dict(video="webinar-reel", accent="#FFD23F", tag="Partner webinar · Promo series",
         title="What does AI change about recognition?",
         text="Launch creative, an agenda reel and a reminder series for a webinar co-hosted with an HR-software partner — every post tracked with its own UTM.",
         result=None, post=None),
    dict(video="hr-simulator", accent="#B9A6FF", tag="Interactive tool · Launch video",
         title="Rehearse the hard HR calls",
         text="“Every HR leader makes a dozen career-shaping calls a year. Now you can rehearse them.” A product-style launch video for an interactive HR-leader simulator.",
         result=None, post="7476218828801212416", poster_bg="#fff"),
]

CAMPAIGNS = [
    dict(key="events", emoji="🎤", color="#C6F432", title="Events &amp; conferences",
         text="Social for HR conferences in India, the Middle East and the US, plus on-ground engagement activations — teasers, live coverage, speaker spotlights and wrap-ups.",
         stats=[("91K+", "impressions"), ("61%", "best engagement")],
         posts=[("Partner at a 100-CHRO summit in Dubai", "7503063166243872768", "61%"),
                ("Leaders' roundtable at a national HR-tech conference", "7336746238005972994", "58%"),
                ("“4,000+ employees. 3 days.” — engagement activation", "7436722175048372224", "50%")]),
    dict(key="webinars", emoji="🎙️", color="#FFD23F", title="Webinars &amp; research reports",
         text="Promo series for co-hosted webinars and research launches — announcement, speakers, agenda, reminders, last call — then key takeaways after. One report was covered by 4 national business publications.",
         stats=[("45%", "best engagement"), ("4", "publications covered a report")],
         posts=[("Webinar takeaways: what makes people go above and beyond", "7340631803692572672", "45%"),
                ("Research partnership with a global workplace-certification body", "7294582692929536000", "23%"),
                ("“Recognition in Practice” session recap", "7445090984906031104", "18%")]),
    dict(key="launches", emoji="🚀", color="#FF6B4A", title="Product launches",
         text="Go-to-market posts for new features and a perks product — problem-first hooks, feature reveals and customer voice. One launch ran at 1.7× the page's average engagement.",
         stats=[("25%", "average engagement"), ("1.7×", "page average")],
         posts=[("“New feature just launched” — travel booking", "7356661663032344576", "54%"),
                ("Financial stress → a perks product that helps", "7369617346186960901", "50%"),
                ("Featured on stage at a global tech keynote", "7474774313393348608", "21%")]),
    dict(key="awards", emoji="🏆", color="#B9A6FF", title="Industry awards",
         text="Co-branded award announcements that put the customer in the spotlight alongside the brand — so both sides share, and the reach doubles.",
         stats=[("88K+", "impressions"), ("49%", "best engagement")],
         posts=[("“Excellence is the outcome of collaboration”", "7419355657516163072", "49%"),
                ("“Winning together hits different”", "7420370274266832896", "47%"),
                ("“This isn't just an award”", "7422157321864179712", "36%")]),
    dict(key="podcast", emoji="🎧", color="#7CE0C3", title="Podcast &amp; HR-leader series",
         text="A weekly series spotlighting HR leaders, plus podcast clips I scripted and self-edited — turning one conversation into several posts.",
         stats=[("180K+", "impressions"), ("25K+", "clicks")],
         posts=[("HR-leader spotlight: rethinking hiring", "7372227186210041856", "47%"),
                ("HR-leader spotlight: transformation", "7365700110002876416", "42%"),
                ("Episode: moving fast without leaving people behind", "7437406984129392641", "41%")]),
    dict(key="moments", emoji="🗓️", color="#FF9ECF", title="Seasonal &amp; culture moments",
         text="Thanksgiving, Employee Appreciation Day, Self-Care Month, Compliment Day — timely posts that give HR leaders something to share.",
         stats=[("19%", "average engagement"), ("64%", "best engagement")],
         posts=[("Thanksgiving thank-you to HR professionals", "7267892582595108864", "64%"),
                ("National Compliment Day", "7288554114668519427", "48%"),
                ("Self-Care Month series", "7224382986354384896", "42%")]),
]

HITS = [  # greatest hits: (hook, id, ER, impressions, month)
    ("We could tell you we make recognition easy. But it lands differently coming from the people who use it.", "7492452741370515456", "66%", "1.5K", "Aug 2026"),
    ("There's usually one person at work who makes the hard weeks survivable.", "7487806543736815616", "64%", "1.6K", "Jul 2026"),
    ("This Thanksgiving, a thank-you to every HR professional.", "7267892582595108864", "64%", "1.8K", "Nov 2024"),
    ("On 3 September, we were in Dubai as the recognition partner for a 100-CHRO summit.", "7503063166243872768", "61%", "2.9K", "Sep 2026"),
    ("4,000+ employees. 3 days. A corporate campus turned into an engagement marketplace.", "7436722175048372224", "50%", "2.4K", "Mar 2026"),
    ("Excellence isn't just a goal; it's the outcome of collaboration.", "7419355657516163072", "49%", "5.3K", "Jan 2026"),
    ("5 missions before 2027 — a game-style carousel for HR leaders.", "7533770075443728384", "40%", "—", "Dec 2026"),
    ("From humble beginnings in Guwahati, Assam, to partnering with global giants.", "7354140804329680896", "34%", "4.9K", "Jul 2025"),
]

STORIES = [("7493624836418809856", "“Every office has them…”"),
           ("7490722689548967936", "“He's a rock. Not going anywhere.”"),
           ("7483160993846640641", "“She closed the deal in stoppage time”")]

LAB = [
    dict(emoji="🧮", title="HR Calculator Suite", url="https://deepmoneyy07.github.io/hr-calculator-suite/",
         text="36 HR and India-payroll calculators in one searchable tool — formula, result and plain-language insight for each.", status="Live"),
    dict(emoji="🎬", title="“Thank you, specifically” video maker", url=None,
         text="Type what a colleague did; AI writes the thank-you and renders a branded 15-second video to share. Pitched with a full business case.", status="Prototype"),
    dict(emoji="📣", title="Employee-advocacy app", url=None,
         text="A tool that makes it easy for employees to share company posts in their own voice.", status="Prototype"),
    dict(emoji="⚙️", title="AI creative workflows", url=None,
         text="Repeatable Claude + ChatGPT workflows for basic designs and video — cutting design-team dependency by about 30%.", status=None),
]

JOBS = [
    ("2025 — now", "Social Media Marketing Specialist", "Vantage Circle · B2B SaaS (employee recognition). Social across LinkedIn, Instagram &amp; X; launches, events, research reports, podcast &amp; newsletter, ghostwriting for 4 senior leaders, AI video."),
    ("2024 — 2025", "Social Media Executive", "Vantage Circle. Helped grow the LinkedIn page from 16K to 20K followers; ran social for international HR conferences in India and Dubai."),
    ("2023 — 2024", "Social Media Executive", "Futurists Marketing &amp; Media (agency). 10+ clients across real estate, F&amp;B, fitness, hospitality and B2B. Employee of the Month."),
    ("2022 — 2023", "Content Writer", "SEO blogs, web copy and education articles for agencies and publishers."),
]

SKILLS = ["LinkedIn", "Instagram", "X", "YouTube", "Facebook", "Reddit", "Storytelling", "Hooks &amp; copy",
          "Short-form video", "Carousels", "Executive ghostwriting", "Campaign planning", "LinkedIn Analytics",
          "Meta Business Suite", "Google Analytics", "HubSpot", "Canva", "CapCut", "Remotion", "Claude",
          "Claude Code", "ChatGPT", "Gemini / Veo", "HeyGen"]

HEAD = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Deepmani Barman — Social, Content &amp; Creative Strategy</title>
<meta name="description" content="Deepmani Barman — B2B social media and content marketer. Storytelling, AI video, campaigns and executive content.">
<meta property="og:title" content="Deepmani Barman — Social, Content &amp; Creative Strategy">
<meta property="og:description" content="I make B2B content people stop for — storytelling, AI video, campaigns and executive voice.">
<meta property="og:image" content="https://deepmoneyy07.github.io/portfolio/assets/img/missions-game.jpg">
"""

# ---------------------------------------------------------------- playful
def playful():
    nums = "\n".join(f'    <div class="stat reveal"><b data-count="{c}" data-prefix="{p}" data-suffix="{s}">{p}{c}{s}</b><span>{l}</span></div>' for c, p, s, l in NUMBERS)
    work = "\n".join(f'''    <article class="card tilt reveal" style="--accent:{w['accent']}">
      <div class="media"{' style="background:'+w['poster_bg']+'"' if w.get('poster_bg') else ''}><video muted loop playsinline preload="none" poster="assets/img/{w['video']}.jpg" data-src="assets/video/{w['video']}.mp4"></video></div>
      <div class="card-body">
        <span class="tag">{w['tag']}</span>
        <h3>{w['title']}</h3>
        <p>{w['text']}</p>
        {f'<p class="result">{w["result"]}</p>' if w['result'] else ''}
        {f'<a class="link" href="{LI}{w["post"]}" target="_blank" rel="noopener">See the post ↗</a>' if w['post'] else ''}
      </div>
    </article>''' for w in WORK)
    camps = "\n".join(f'''    <article class="camp reveal" style="--c:{c['color']}">
      <div class="camp-top"><span class="camp-emoji">{c['emoji']}</span><h3>{c['title']}</h3></div>
      <p>{c['text']}</p>
      <div class="camp-stats">{''.join(f'<div><b>{v}</b><span>{l}</span></div>' for v, l in c['stats'])}</div>
      <ul class="camp-posts">{''.join(f'<li><a href="{LI}{i}" target="_blank" rel="noopener"><span>{t}</span><em>{e}</em></a></li>' for t, i, e in c['posts'])}</ul>
    </article>''' for c in CAMPAIGNS)
    hits = "\n".join(f'''    <a class="hit reveal" href="{LI}{i}" target="_blank" rel="noopener">
      <b>{e}</b><span class="hit-label">engagement</span>
      <p>“{h}”</p>
      <span class="hit-meta">{m}{' · '+imp+' impressions' if imp!='—' else ''} ↗</span>
    </a>''' for h, i, e, imp, m in HITS)
    stories = "\n".join(f'    <div class="embed reveal" data-embed="{i}"><button>▶ Load {t}</button></div>' for i, t in STORIES)
    lab = "\n".join(
        (f'    <a class="lab-card reveal" href="{x["url"]}" target="_blank" rel="noopener">' if x['url'] else '    <div class="lab-card reveal">') +
        f'<span class="lab-emoji">{x["emoji"]}</span><h3>{x["title"]}</h3><p>{x["text"]}</p>' +
        ({'Live': '<span class="live">Live — try it ↗</span>', 'Prototype': '<span class="proto">Prototype</span>', None: ''}[x['status']]) +
        ('</a>' if x['url'] else '</div>') for x in LAB)
    jobs = "\n".join(f'    <li class="reveal"><span class="when">{w}</span><h3>{t}</h3><p>{d}</p></li>' for w, t, d in JOBS)
    chips = "".join(f"<span>{s}</span>" for s in SKILLS)
    marquee = "".join(f"<span>{w}</span><span>✦</span>" for w in ["LinkedIn", "Instagram", "X", "YouTube", "Facebook", "Reddit", "Events", "Launches", "AI Video", "Storytelling"]) * 2
    return HEAD + f'''<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;700&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="styles.css">
</head>
<body>
<div class="cursor-blob" aria-hidden="true"></div>
<header class="nav">
  <a href="#top" class="logo">DB<span>.</span></a>
  <nav>
    <a href="#work">Work</a>
    <a href="#campaigns">Campaigns</a>
    <a href="#ai">AI Lab</a>
    <a href="#about">About</a>
    <a href="#contact" class="nav-cta">Let's talk</a>
  </nav>
</header>
<main id="top">

<section class="hero">
  <div class="blob b1"></div><div class="blob b2"></div><div class="blob b3"></div>
  <p class="eyebrow reveal">Social · Content · Creative Strategy — Guwahati, India</p>
  <h1 class="reveal">Hi, I'm Deepmani.<br>I make B2B content that <span class="rotator" aria-live="polite"><span class="word">stops the scroll.</span></span></h1>
  <p class="lede reveal">Nearly 3 years running social for a global B2B SaaS brand — events, launches, awards, podcasts, storytelling videos and executive voice. Lately, a lot of it made with AI.</p>
  <div class="hero-ctas reveal">
    <a href="#work" class="btn btn-primary">See the work ↓</a>
    <a href="#contact" class="btn btn-ghost">Get in touch</a>
  </div>
  <div class="sticker s1">AI Trailblazer 🏅</div>
  <div class="sticker s2">5× Spot Award ⭐</div>
</section>

<div class="marquee" aria-hidden="true"><div class="track">{marquee}</div></div>

<section class="numbers">
  <h2 class="section-title reveal">By the numbers</h2>
  <div class="stat-grid">
{nums}
  </div>
  <p class="fine reveal">{NUMBERS_NOTE}</p>
</section>

<section id="work" class="work">
  <h2 class="section-title reveal">Featured work</h2>
  <p class="section-sub reveal">Scroll past and they play. Every piece here went live on social.</p>
  <div class="cards">
{work}
  </div>
</section>

<section id="campaigns" class="campaigns">
  <h2 class="section-title reveal">Campaigns</h2>
  <p class="section-sub reveal">The recurring work behind the page — each with the posts that did best. Click any post to see it on LinkedIn.</p>
  <div class="camp-grid">
{camps}
  </div>
</section>

<section class="hits">
  <h2 class="section-title reveal">Greatest hits</h2>
  <p class="section-sub reveal">The posts people stopped for. Numbers are LinkedIn engagement rate.</p>
  <div class="hit-grid">
{hits}
  </div>
</section>

<section class="stories">
  <h2 class="section-title reveal">Fully AI-generated storytelling</h2>
  <p class="section-sub reveal">AI characters, story, script and animation — made with a small team. These earned us the <b>AI Trailblazer</b> badge and ran at <b>10–13% engagement</b>, well above our ~7% video average.</p>
  <div class="embeds">
{stories}
  </div>
  <p class="fine reveal">Posts load from LinkedIn when you click.</p>
</section>

<section id="ai" class="lab">
  <h2 class="section-title reveal">AI Lab</h2>
  <p class="section-sub reveal">Things I build with Claude, Claude Code and ChatGPT so a small team can ship more.</p>
  <div class="lab-grid">
{lab}
  </div>
</section>

<section id="about" class="about">
  <h2 class="section-title reveal">The path so far</h2>
  <ol class="timeline">
{jobs}
  </ol>
  <div class="skills reveal"><h3>Toolkit</h3><div class="chips">{chips}</div></div>
</section>

<section id="contact" class="contact">
  <h2 class="big reveal">Got a story that needs telling?</h2>
  <div class="contact-links reveal">
    <a class="btn btn-primary" href="mailto:{EMAIL}">{EMAIL}</a>
    <a class="btn btn-ghost" href="{LINKEDIN}" target="_blank" rel="noopener">LinkedIn ↗</a>
  </div>
</section>
</main>
<footer class="foot">© 2026 Deepmani Barman · Made with a lot of coffee and a little AI · <a href="minimal/">Prefer it quiet? See the minimal version →</a></footer>
<script src="main.js"></script>
</body>
</html>
'''

# ---------------------------------------------------------------- minimal
def minimal():
    nums = "".join(f'<div><b>{p}{c}{s}</b><span>{l}</span></div>' for c, p, s, l in NUMBERS)
    work = "".join(f'''<figure><video muted loop playsinline autoplay preload="metadata" poster="../assets/img/{w['video']}.jpg" src="../assets/video/{w['video']}.mp4"></video>
<figcaption><h3>{w['title']}</h3><p>{w['text']}{(' <b>'+w['result']+'.</b>') if w['result'] else ''}{f' <a href="{LI}{w["post"]}" target="_blank" rel="noopener">Post ↗</a>' if w['post'] else ''}</p></figcaption></figure>''' for w in WORK)
    camps = "".join(f'''<div class="row"><h3>{c['title'].replace('&amp;','&amp;')}</h3><div><p>{c['text']} <span class="muted">{' · '.join(v+' '+l for v, l in c['stats'])}</span></p>
<ul>{''.join(f'<li><a href="{LI}{i}" target="_blank" rel="noopener">{t}</a> <span class="muted">{e}</span></li>' for t, i, e in c['posts'])}</ul></div></div>''' for c in CAMPAIGNS)
    hits = "".join(f'<li><a href="{LI}{i}" target="_blank" rel="noopener">“{h}”</a> <span class="muted">{e} · {m}</span></li>' for h, i, e, imp, m in HITS)
    stories = " · ".join(f'<a href="{LI}{i}" target="_blank" rel="noopener">{t}</a>' for i, t in STORIES)
    lab = "".join(f'<li>{"<a href=%s target=_blank rel=noopener>%s</a>" % (x["url"], x["title"]) if x["url"] else x["title"]}{" <span class=muted>(" + x["status"].lower() + ")</span>" if x["status"] == "Prototype" else ""} — {x["text"]}</li>' for x in LAB)
    jobs = "".join(f'<div class="row"><h3><span class="muted">{w}</span></h3><div><p><b>{t}</b><br>{d}</p></div></div>' for w, t, d in JOBS)
    return HEAD + f'''<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Instrument+Serif&display=swap" rel="stylesheet">
<style>
*{{box-sizing:border-box;margin:0;padding:0}}
body{{font:16px/1.65 Inter,system-ui,sans-serif;color:#1a1a1a;background:#fbfaf7;-webkit-font-smoothing:antialiased}}
.wrap{{max-width:860px;margin:0 auto;padding:72px 28px 40px}}
a{{color:inherit;text-decoration:underline;text-decoration-color:#c8c4bb;text-underline-offset:3px}}
a:hover{{text-decoration-color:#1a1a1a}}
header{{display:flex;justify-content:space-between;font-size:14px;margin-bottom:96px}}
header nav a{{margin-left:20px;text-decoration:none;color:#6b675f}} header nav a:hover{{color:#1a1a1a}}
h1{{font:400 clamp(40px,6vw,64px)/1.08 "Instrument Serif",Georgia,serif;letter-spacing:-.01em;margin-bottom:24px}}
h1 i{{color:#6b675f}}
.lede{{font-size:18px;color:#444;max-width:600px}}
section{{margin-top:96px}}
h2{{font-size:13px;font-weight:600;letter-spacing:.08em;text-transform:uppercase;color:#6b675f;padding-bottom:12px;border-bottom:1px solid #e4e0d8;margin-bottom:28px}}
h3{{font-size:16px;font-weight:600}}
.muted{{color:#8a857c}}
.nums{{display:grid;grid-template-columns:repeat(3,1fr);gap:28px 24px}}
.nums b{{display:block;font:400 40px/1 "Instrument Serif",Georgia,serif}} .nums span{{font-size:14px;color:#6b675f}}
.fine{{font-size:13px;color:#8a857c;margin-top:24px}}
.work{{display:grid;grid-template-columns:repeat(3,1fr);gap:24px}}
figure video{{width:100%;aspect-ratio:4/5;object-fit:cover;border-radius:6px;background:#eee;display:block;margin-bottom:12px}}
figcaption p{{font-size:14px;color:#555;margin-top:4px}}
.row{{display:grid;grid-template-columns:220px 1fr;gap:24px;padding:20px 0;border-bottom:1px solid #eeeae3}}
.row:last-child{{border:0}}
.row p{{color:#444}}
ul{{list-style:none}} .row ul{{margin-top:10px}} .row li,.list li{{padding:4px 0}}
.list li{{padding:10px 0;border-bottom:1px solid #eeeae3}}
.chips{{color:#444}}
footer{{margin-top:120px;padding-top:24px;border-top:1px solid #e4e0d8;font-size:14px;color:#8a857c;display:flex;justify-content:space-between;flex-wrap:wrap;gap:12px}}
@media (max-width:700px){{.nums,.work{{grid-template-columns:1fr 1fr}}.row{{grid-template-columns:1fr;gap:6px}}header{{margin-bottom:56px}}}}
@media (prefers-reduced-motion:reduce){{video{{display:none}}}}
</style>
</head>
<body>
<div class="wrap">
<header><span>Deepmani Barman</span><nav><a href="#work">Work</a><a href="#campaigns">Campaigns</a><a href="#about">About</a><a href="#contact">Contact</a></nav></header>

<h1>I make B2B content<br>that people <i>stop for.</i></h1>
<p class="lede">Social, content and creative strategy. Nearly 3 years running social for a global B2B SaaS brand — events, launches, awards, podcasts, storytelling videos and executive voice. Based in Guwahati, India. AI Trailblazer badge · 5× Spot Award.</p>

<section><h2>By the numbers</h2><div class="nums">{nums}</div><p class="fine">{NUMBERS_NOTE}</p></section>

<section id="work"><h2>Featured work</h2><div class="work">{work}</div></section>

<section id="campaigns"><h2>Campaigns</h2>{camps}</section>

<section><h2>Greatest hits</h2><ul class="list">{hits}</ul></section>

<section><h2>AI storytelling</h2><p>Fully AI-generated story videos — characters, script and animation, made with a small team. They earned the AI Trailblazer badge and ran at 10–13% engagement, well above the ~7% video average.</p><p style="margin-top:10px">{stories}</p></section>

<section id="ai"><h2>AI lab</h2><ul class="list">{lab}</ul></section>

<section id="about"><h2>Experience</h2>{jobs}<p class="chips" style="margin-top:24px"><span class="muted">Toolkit —</span> {", ".join(SKILLS)}.</p></section>

<section id="contact"><h2>Contact</h2><p style="font:400 32px/1.3 'Instrument Serif',Georgia,serif"><a href="mailto:{EMAIL}">{EMAIL}</a><br><a href="{LINKEDIN}" target="_blank" rel="noopener">LinkedIn ↗</a></p></section>

<footer><span>© 2026 Deepmani Barman</span><a href="../">See the playful version →</a></footer>
</div>
</body>
</html>
'''

if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    open(os.path.join(here, "index.html"), "w").write(playful())
    os.makedirs(os.path.join(here, "minimal"), exist_ok=True)
    open(os.path.join(here, "minimal", "index.html"), "w").write(minimal())
    print("built index.html + minimal/index.html")
