#!/usr/bin/env python3
"""Build the static pages of giovannicallahan.github.io from one shared header and footer.

Run from the repository root:  python3 build.py
Edit the copy in this file, then re-run; the .html files are generated.
"""
from pathlib import Path

ROOT = Path(__file__).parent
SITE = "https://giovannicallahan.github.io"
NEUROAPP = "https://gyrafold.com/"
COSMOS = "https://mirascosmos.space/"
COSMOS_PREVIEW = "/img/work-miras-cosmos.jpg"
COGVIZ = "https://cogviz-research-studio.streamlit.app/"
COMPNEURO = "https://compneuro-study-tool.onrender.com/"
GITHUB = "https://github.com/giovannicallahan"

CSP = ("default-src 'self'; img-src 'self' data:; style-src 'self'; script-src 'self'; "
       "font-src 'self'; connect-src https://formspree.io; form-action 'self' https://formspree.io; "
       "object-src 'none'; base-uri 'none'")

MARK = ('<svg viewBox="0 0 26 26" aria-hidden="true"><circle cx="13" cy="13" r="11.5" fill="none" '
        'stroke="currentColor" stroke-width="1.6"/><path d="M4.5 18.5 C10 18.5, 9.5 7.5, 21.5 7.5" fill="none" '
        'stroke="#14a3a1" stroke-width="2.2" stroke-linecap="round"/><path d="M13 1.5v3M13 21.5v3M1.5 13h3M21.5 13h3" '
        'stroke="currentColor" stroke-width="1.6"/></svg>')

NAV = [("Experiment", "/experiment.html"), ("Tools", "/projects/"), ("About", "/about.html"),
       ("CV", "/Giovanni_Callahan_CV.pdf"), ("Contact", "/contact.html")]

# One line under each tool page, so feedback sits with the tools and not in the site footer.
TOOL_FEEDBACK = """
<section class="tool-feedback">
  <div class="wrap">
    <p>Found a bug or have an idea for a tool? <a href="/feedback.html">Send feedback</a>.</p>
  </div>
</section>"""

# The five pieces of work shown on the home page and (tools only) on the Tools page.
WORK = [
    ("experiment", "/experiment.html", "Which one is the best value?",
     "My current experiment asks when people stop weighing their options and reach for a rule of thumb.",
     "Study in development. No results yet.", ["Behavioral experiment", "Runs in the browser"],
     "An example trial: four pasta brands with a price and a quality score each"),
    ("gyrafold", "/projects/gyrafold.html", "Gyrafold",
     "A 3D atlas of 300+ brain structures. Tap a structure to see what it does, then quiz yourself.",
     "", ["3D atlas", "Free, no account"],
     "Gyrafold atlas: one brain region selected on the 3D model, with its notes in the side panel"),
    ("cogviz", "/projects/cogviz.html", "CogViz Research Studio",
     "A planner for psychology experiments: compare designs, plan the analysis and export the plan.",
     "", ["Python", "Streamlit"],
     "CogViz Research Studio: the Question step, first of five steps for planning a study"),
    ("vector-guild", "/projects/vector-guild.html", "Mira’s Cosmos",
     "Fly to 150 planets with Mira. Learn maths, logic and science as you land a shuttle, test a forecast or measure a qubit.",
     "", ["Web v5.1.0", "Free, no account"],
     "A satellite approaches a blue and violet wormhole in Mira’s Cosmos"),
    ("compneuro", "/projects/compneuro.html", "CompNeuro Study Tool",
     "A guide to 44 computational models of mind and brain. Move a slider, watch the curve change, and read the equation one step at a time.",
     "", ["Python", "Dash"],
     "CompNeuro Study Tool page for signal detection theory, with a slider beside an accuracy curve"),
]


def work_cards(keys):
    out = []
    for key, href, name, text, status, tags, alt in WORK:
        if key not in keys:
            continue
        preview = COSMOS_PREVIEW if key == "vector-guild" else f"/img/work-{key}.webp?v=2"
        tag_html = "".join(f"<li>{t}</li>" for t in tags)
        status_html = f'\n      <p class="work-status">{status}</p>' if status else ""
        out.append(f"""    <li class="work-card">
      <a href="{href}"><img src="{preview}" width="800" height="500" loading="lazy" alt="{alt}"></a>
      <h3><a href="{href}">{name}</a></h3>
      <p>{text}</p>{status_html}
      <ul class="tags">{tag_html}</ul>
    </li>""")
    return "\n".join(out)

EXT = 'rel="noopener noreferrer" target="_blank"'


def page(path, title, description, body, active=None, theme="", og_image="/img/og-home.png", feedback=False):
    nav = "\n".join(
        f'      <li><a href="{href}"{" aria-current=\"page\"" if label == active else ""}>{label}</a></li>'
        for label, href in NAV)
    canonical = SITE + ("/" if path == "index.html" else "/" + path)
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="referrer" content="strict-origin-when-cross-origin">
<title>{title}</title>
<meta name="description" content="{description}">
<link rel="canonical" href="{canonical}">
<meta property="og:type" content="website">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{description}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{SITE}{og_image}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="{'#10153a' if theme == 'neuro' else '#071523'}">
<link rel="icon" href="/img/favicon.svg" type="image/svg+xml">
<link rel="preload" href="/fonts/instrument-sans-var.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/fonts/newsreader.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/css/site.css">
<script src="/js/site.js" defer></script>
</head>
<body{f' class="{theme}"' if theme else ''}>
<a class="skip" href="#main">Skip to content</a>
<header class="site-nav">
  <nav class="wrap" aria-label="Main">
    <a class="wordmark" href="/">{MARK}Giovanni Callahan</a>
    <button class="nav-toggle" aria-expanded="false" aria-controls="nav-links">Menu</button>
    <ul class="nav-links" id="nav-links">
{nav}
    </ul>
  </nav>
</header>
<main id="main">
{body}{TOOL_FEEDBACK if feedback else ""}
</main>
<footer class="site-foot">
  <div class="wrap">
    <p>© 2026 Giovanni Callahan. This site uses no cookies or trackers.</p>
    <ul>
      <li><a href="{GITHUB}" {EXT}>GitHub</a></li>
      <li><a href="/contact.html">Contact</a></li>
    </ul>
  </div>
</footer>
</body>
</html>
"""
    out = ROOT / path
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding="utf-8")
    print("wrote", path)


# ── Home ─────────────────────────────────────────────────────────────────────
page("index.html", "Giovanni Callahan — psychology, decisions and the brain",
     "Undergraduate researcher in the Feghhi Lab at Arizona State University and Marine Corps veteran. I study how people decide where to spend effort, and I build free tools for research and learning.",
     body=f"""
<section class="hero hero-portrait">
  <div class="wrap">
    <div class="hero-copy">
      <h1><em>Researcher.</em> Marine veteran. Builder of research and learning tools.</h1>
      <p class="affil">Undergraduate researcher in the Feghhi Lab at Arizona State University</p>
      <p class="lede">I study how people decide where to spend mental and physical effort. I build free
      tools for research and learning: a 3D atlas of <strong>300+ brain structures</strong>, a planner for
      psychology experiments, a space game with <strong>5,510 missions</strong> across 150 planets, from everyday maths to quantum physics, and
      a study guide to 44 computational models.</p>
      <p class="ask">I am looking for research assistant and post-baccalaureate positions that begin in 2027.</p>
      <div class="actions">
        <a class="btn btn-primary" href="/experiment.html">See my current research</a>
        <a class="btn btn-ghost" href="/Giovanni_Callahan_CV.pdf">Download my CV</a>
      </div>
    </div>
    <div class="portrait" role="img" aria-label="Portrait of Giovanni Callahan"></div>
  </div>
</section>

<section class="section" aria-labelledby="how-h">
  <div class="wrap">
    <h2 id="how-h">From signal to model</h2>
    <figure class="plot">
      <canvas id="calibration" role="img" aria-label="Animated plot: a noisy signal settles, trial results accumulate into proportions at nine stimulus strengths, and an S-shaped psychometric curve is fitted through them, marking the detection threshold."></canvas>
      <figcaption>
        <span>A noisy signal becomes data, and data becomes a model. Each run is freshly simulated.</span>
        <ol class="stage-list" aria-hidden="true">
          <li data-stage>Signal</li><li data-stage>Data</li><li data-stage>Model</li>
        </ol>
      </figcaption>
    </figure>
  </div>
</section>

<section class="section" aria-labelledby="work-h">
  <div class="wrap">
    <h2 id="work-h">Selected work</h2>
    <ul class="work work-5">
{work_cards(("experiment", "gyrafold", "cogviz", "vector-guild", "compneuro"))}
    </ul>
  </div>
</section>
""")

# ── Tools (index of the tools) ─────────────────────────────────────────
page("projects/index.html", "Tools — Giovanni Callahan",
     "Four free tools I built for research and learning: a 3D brain atlas, a planner for psychology experiments, a maths game, and a guide to computational models.",
     active="Tools", feedback=True, body=f"""
<section class="page-hero">
  <div class="wrap">
    <h1>Tools</h1>
    <p class="lede">Four free tools I built for research and learning. Each runs in a browser, with no account.</p>
    <ul class="work">
{work_cards(("gyrafold", "cogviz", "vector-guild", "compneuro"))}
    </ul>
  </div>
</section>
""")

# ── About ────────────────────────────────────────────────────────────────────
page("about.html", "About — Giovanni Callahan",
     "Marine Corps veteran and psychology student at Arizona State University, studying decisions under cognitive and physical demand.",
     active="About", body="""
<section class="about-hero">
  <div class="wrap">
    <div>
      <h1>I spent five years making instruments tell the truth. Now I study how people decide.</h1>
      <p class="lede">I'm Giovanni Callahan, a Marine Corps veteran and psychology student at Arizona State
      University. I am looking for research assistant and post-baccalaureate positions that begin in 2027.</p>
      <div class="actions">
        <a class="btn btn-primary" href="/Giovanni_Callahan_CV.pdf">Download my CV</a>
        <a class="btn btn-ghost" href="/contact.html">Get in touch</a>
      </div>
    </div>
    <dl class="glance" aria-label="At a glance">
      <div><dt>Degree</dt><dd>B.S. Psychology, Arizona State University, expected spring 2027</dd></div>
      <div><dt>GPA</dt><dd>4.0</dd></div>
      <div><dt>Research</dt><dd>Feghhi lab: decisions under cognitive and physical demand</dd></div>
      <div><dt>Service</dt><dd>U.S. Marine Corps, 2017–2022</dd></div>
      <div><dt>Goal</dt><dd>Ph.D. in cognitive or computational neuroscience</dd></div>
    </dl>
  </div>
</section>

<section class="section" aria-labelledby="path-h">
  <div class="wrap">
    <div class="section-head"><h2 id="path-h">How I got here</h2></div>
    <ol class="timeline">
      <li>
        <p class="when">2017–2022</p>
        <div>
          <h3>U.S. Marine Corps</h3>
          <p>I served as a Navigational Aids Technician. My team set up, aligned and calibrated navigation
          systems in demanding conditions, and as an instructor I trained other Marines to do the same.
          That work was about turning noisy signals into readings you can trust.</p>
        </div>
      </li>
      <li>
        <p class="when">Now</p>
        <div>
          <h3>Psychology at Arizona State University</h3>
          <p>Psychology asks a version of the same question about people. I hold a 4.0 GPA and will be the
          first person in my family to earn a bachelor's degree.</p>
        </div>
      </li>
      <li>
        <p class="when">Now</p>
        <div>
          <h3>Research in Dr. Iman Feghhi's lab</h3>
          <p>I lead the development of a study on what happens when people face cognitive and physical
          demands at the same time. I programmed the experiment in PsychoPy and help train the research
          assistants who run it. <a href="/experiment.html">See the online version.</a></p>
        </div>
      </li>
      <li>
        <p class="when">2027</p>
        <div>
          <h3>What comes next</h3>
          <p>A research assistant or post-baccalaureate position, on the way to a Ph.D. in cognitive or
          computational neuroscience.</p>
        </div>
      </li>
    </ol>
  </div>
</section>

<section class="section" aria-labelledby="work-h">
  <div class="wrap about-cols">
    <div>
      <h2 id="work-h">What I'm interested in</h2>
      <ul class="tags">
        <li>Decision-making</li><li>Resource rationality</li><li>Effort</li>
        <li>Perception and action</li><li>Computational models</li><li>Neural networks</li></ul>
    </div>
    <div>
      <h2>What I work with</h2>
      <ul class="tags">
        <li>Python</li><li>pandas</li><li>SciPy</li><li>statsmodels</li><li>matplotlib</li><li>PsychoPy</li></ul>
    </div>
  </div>
</section>
""")

# ── Experiment (introduction; the task itself is /study/) ────────────────────
page("experiment.html", "Experiment — when do people reach for a rule of thumb?",
     "Two online decision tasks: judge whether eight digits add up to more than a number while holding letters in mind, or pick the best-value brand while holding a pattern in mind. 12 to 15 minutes in your browser.",
     active="Experiment", body="""
<section class="page-hero">
  <div class="wrap split">
    <div>
      <h1>When do people reach for a rule of thumb?</h1>
      <p class="lede">My current experiment asks when people stop working an answer out and reach for a
      rule of thumb. There are two tasks. In More or less, you decide whether eight digits add up to more than a given number while holding a string of letters in mind. In Product choice, you pick the best value among four brands of a food product while holding a pattern of squares in mind.</p>
      <form class="version-form" action="/study/" method="get">
        <div class="field"><label for="v-type">Version</label>
          <select id="v-type" name="version">
            <option value="S">More or less: digit totals, letter memory</option>
            <option value="B">Product choice: food products, pattern memory</option>
          </select></div>
        <div class="field"><label for="v-limit">Time limit per trial</label>
          <select id="v-limit" name="limit">
            <option value="4">4 seconds</option><option value="6">6 seconds</option><option value="8">8 seconds</option>
            <option value="12" selected>12 seconds</option><option value="20">20 seconds</option><option value="none">No limit</option>
          </select></div>
        <div class="field"><label for="v-len">Length</label>
          <select id="v-len" name="debug">
            <option value="1">Demo: about 4 minutes, not saved</option>
            <option value="0">Full: 12 to 15 minutes, saved</option>
          </select></div>
        <button class="btn btn-primary" type="submit">Start</button>
      </form>
      <p class="note">Works on a phone or a computer.</p>
    </div>
    <table class="pasta" aria-label="Example trial: four brands of pasta with price and quality score">
      <thead><tr><th></th><th>Velmo</th><th>Tarsi</th><th>Quendo</th><th>Bafra</th></tr></thead>
      <tbody>
        <tr><th>Price</th><td>$1.25</td><td class="best">$1.75</td><td>$3.50</td><td>$2.50</td></tr>
        <tr><th>Quality</th><td>3/10</td><td class="best">9/10</td><td>10/10</td><td>4/10</td></tr>
      </tbody>
      <caption>An example Product choice trial. The cheapest brand is not the best value here.</caption>
    </table>
  </div>
</section>
<section class="section" aria-labelledby="expect-h">
  <div class="wrap">
    <div class="section-head"><h2 id="expect-h">What to expect</h2></div>
    <ul class="feature-list">
      <li><strong>A short practice first</strong><span>Each task starts with practice trials and feedback, so the rule is clear before anything counts.</span></li>
      <li><strong>Two tasks</strong><span>More or less: hold a string of letters while judging whether eight digits add up to more than a given number. Product choice: hold squares on a grid while choosing among food products with made-up brand names.</span></li>
      <li><strong>Two parts</strong><span>One part has a small memory load on each trial and the other a larger one: 20 trials each in More or less, 44 choices each in Product choice.</span></li>
      <li><strong>Anonymous responses</strong><span>The task does not ask for your name or email. Your choices and their timing are saved under a random code when you finish.</span></li>
      <li><strong>Just looking?</strong><span>The demo runs a few trials and saves nothing. A full session saves your responses.</span></li>
    </ul>
  </div>
</section>
""")

# ── Mira’s Cosmos (keep /vector-guild/ accessible for existing browser saves) ─────
page("projects/vector-guild.html", "Mira’s Cosmos v5.1.0 — explore 15 universes",
     "Fly to 150 planets with Mira. Explore maths, science and logic in 5,510 missions and 150 Discovery labs. Play for free or bring your MathCosmos save.",
     active="Tools", feedback=True, og_image=COSMOS_PREVIEW, body=f"""
<section class="page-hero">
  <div class="wrap split">
    <div>
      <p class="note">Web v5.1.0 · Free to play · No account needed</p>
      <h1>Mira’s Cosmos</h1>
      <p class="lede">Meet Mira, choose a universe and pilot your ship to a planet. Start with a shipment of rivets, find a distant star or figure out whether to trust a weather alert.</p>
      <div class="actions">
        <a class="btn btn-primary" href="{COSMOS}">Play Mira’s Cosmos</a>
        <a class="btn btn-ghost" href="/vector-guild/">Play with my old save</a>
      </div>
      <p class="note"><a href="{GITHUB}/vector-guild/releases/download/v5.1.0/MirasCosmos-5.1.0.apk">Download Mira’s Cosmos 5.1.0 for Android (APK)</a><br>
        <a href="{GITHUB}/vector-guild/releases/tag/v5.1.0">Release notes and SHA-256 checksum</a></p>
      <p class="note">Already have MathCosmos on Android? Back up your save, then install the APK over MathCosmos and tap <strong>Update</strong>. <strong>Never uninstall MathCosmos to upgrade.</strong> Removing it can erase your progress.</p>
    </div>
    <a class="plot flush" href="{COSMOS}"><img src="{COSMOS_PREVIEW}" width="1200" height="750" alt="Launch Mira’s Cosmos and fly through the Einstein–Rosen bridge"></a>
  </div>
</section>
<section class="section" aria-labelledby="save-h">
  <div class="wrap">
    <h2 id="save-h">Already played MathCosmos?</h2>
    <p>Open <a href="{COSMOS}">mirascosmos.space</a> in the same browser on the same device. Choose <strong>Copy my MathCosmos save</strong> on the welcome screen or find it under <strong>Flight log → Back up or restore save</strong>.</p>
    <p>The original save stays here. After copying, the two sites save your progress separately. To switch devices or bring a save from Android, download a backup from the game you played and restore the file on the new site.</p>
  </div>
</section>
<section class="section" aria-labelledby="vg-h">
  <div class="wrap">
    <div class="section-head"><h2 id="vg-h">What’s inside</h2></div>
    <ul class="feature-list">
      <li><strong>150 planets, 5,510 missions</strong><span>Pinch to zoom on the universe map, then tap a galaxy to fly. Find a star in <a href="{COSMOS}voyage.html?realm=astro">Astronomy</a>, trace a signal through <a href="{COSMOS}voyage.html?realm=circuits">Logic circuits</a> or visit Probability and Statistics in <a href="{COSMOS}index.html#system/chance">Likelihood</a>.</span></li>
      <li><strong>46 star trails</strong><span>Open Atlas and try Find a hidden world. Follow the evidence across three missions, unlock an experiment and find your star in My sky.</span></li>
      <li><strong>32 films and 3D models</strong><span>Watch a demonstration in the Observatory, predict what will happen and try it yourself. Pin one run to compare your results.</span></li>
      <li><strong>18 arcade stages</strong><span>Thread a spacecraft through speed gates, time a landing burn or plan the last shots of a basketball game.</span></li>
      <li><strong>A Discovery lab on every planet</strong><span>Launch a rescue pod, trade rivets or measure a qubit. Change one thing at a time and see what happens without affecting your score.</span></li>
      <li><strong>47 activities in Mira’s Toolkit</strong><span><a href="{COSMOS}realm.html?realm=found&amp;hack=F01">Try the power trick</a>. Rearrange 22 × 22 rivets to see why 30 × 14 + 64 works. Pin a technique, solve it twice with fresh numbers and revisit it later.</span></li>
      <li><strong>Fly a delivery</strong><span>Plot a course in <a href="{COSMOS}realm.html?realm=found&amp;flight=1">Orbital Courier</a>. Make four deliveries using speed, time and direction. Adjust your flight plan and see where you land.</span></li>
      <li><strong>Science experiments</strong><span>Count the atoms in a <a href="{COSMOS}realm.html?realm=found&amp;world=chem&amp;hack=CH01">water molecule</a> or explore how <a href="{COSMOS}realm.html?realm=found&amp;world=quantum&amp;hack=QM02">quantum paths</a> can cancel each other.</span></li>
      <li><strong>Four stations in the Supply Depot</strong><span>Try the crane, <a href="{COSMOS}realm.html?realm=found&amp;lab=shuttle">land a supply shuttle</a>, stack water jugs or fill boxes of rations. Experiment in free play or solve the first four Foundations missions to earn XP.</span></li>
      <li><strong>Quick methods</strong><span>Find a shortcut or worked example in every lesson. Learn to <a href="{COSMOS}realm.html?realm=found&amp;method=q31">estimate √7 and √10</a> or <a href="{COSMOS}realm.html?realm=found&amp;method=q11">calculate percentages in your head</a> one step at a time.</span></li>
      <li><strong>1,574 spoken lessons</strong><span><a href="{COSMOS}voyage.html?realm=chem&amp;lesson=1">Meet Mira in Chemistry</a> or search by topic. Preview a lesson, revisit tricky questions and choose from 24 music tracks.</span></li>
      <li><strong>The people behind the maths</strong><span>Earn stardust by solving missions and spend it to meet 48 mathematicians, physicists and computing pioneers. Each has a short biography.</span></li>
      <li><strong>Further reading</strong><span>Foundations and Calculus 1 missions link to the matching OpenStax section. Linear algebra missions link to the MIT OpenCourseWare 18.06 lectures.</span></li>
    </ul>
  </div>
</section>
""")

# ── Gyrafold ─────────────────────────────────────────────────────────────────
page("projects/gyrafold.html", "Gyrafold — explore the human brain in 3D",
     "A free 3D brain atlas that runs in your browser: spin and slice the brain, tap any of 300+ structures to learn what it does, and quiz yourself with spaced review.",
     active="Tools", feedback=True, theme="neuro", og_image="/img/og-neuroapp.png", body=f"""
<section class="page-hero">
  <div class="wrap split">
    <div>
      <h1>Gyrafold</h1>
      <p class="lede">Explore the human brain in 3D, right in your browser. Tap a structure to see what it
      does and what it connects to, then quiz yourself until the names stick.</p>
      <div class="actions">
        <a class="btn btn-primary" href="{NEUROAPP}">Open Gyrafold</a>
        <a class="btn btn-ghost" href="{NEUROAPP}atlas-viewer.html?start=tour">Take the 5-minute tour</a>
      </div>
      <p class="note">Free. No account. Works on a phone.</p>
    </div>
    <div class="brain-shot"><img src="/img/brain-oblique.webp" width="900" height="603" alt="Colour-coded 3D model of the human brain, seen from the left and slightly above"></div>
  </div>
</section>

<section class="section" aria-labelledby="raster-h">
  <div class="wrap">
    <h2 id="raster-h">How a brain signals</h2>
    <figure class="raster">
      <canvas id="raster" role="img" aria-label="Animated spike raster: rows of tick marks show model neurons firing; at each stimulus, highlighted in cyan, most neurons fire together."></canvas>
      <figcaption>Each row is a model neuron and each tick is a spike. Most of the time the neurons fire at
      random; when a stimulus arrives (the cyan band), many fire together. This is a simulation for
      illustration, not recorded data.</figcaption>
    </figure>
  </div>
</section>

<section class="section" aria-labelledby="what-h">
  <div class="wrap split">
    <div>
      <h2 id="what-h">What you can do</h2>
      <ul class="feature-list">
        <li><strong>Explore in 3D</strong><span>Rotate, zoom and cut through the brain on three planes. Isolate any region to see it alone.</span></li>
        <li><strong>Drill into the parts</strong><span>Open a region such as the thalamus and step into each of its nuclei, with what each one does.</span></li>
        <li><strong>Learn at your level</strong><span>Beginner and expert lessons for each structure, with every claim linked to its source.</span></li>
        <li><strong>Practice that sticks</strong><span>Find-it and name-it quizzes with spaced review bring back what you are about to forget.</span></li>
        <li><strong>Use it anywhere</strong><span>On a phone the panel becomes a sheet you drag up; one finger rotates, two fingers zoom.</span></li>
      </ul>
    </div>
    <div><img class="phone-shot" src="/img/neuroapp-phone.webp" width="390" height="664" alt="Gyrafold on a phone: the brain at the top and a structure page for the left superior frontal gyrus in a sheet below" loading="lazy"></div>
  </div>
</section>

<section class="section" aria-labelledby="made-h">
  <div class="wrap">
    <h2 id="made-h">How it's made</h2>
    <ul class="feature-list">
      <li><strong>Real anatomy</strong><span>The 3D models come from the SPL/NAC Brain Atlas (Halle et al., 2017). A Python and VTK pipeline converts its 359 source files into 328 web-ready models.</span></li>
      <li><strong>Cited lessons</strong><span>Every point in a lesson links to its source, mostly peer-reviewed StatPearls chapters and OpenStax textbooks.</span></li>
      <li><strong>Learning science</strong><span>Quizzes use retrieval practice and a Leitner spaced-review schedule, and they ask how confident you were.</span></li>
      <li><strong>Private by design</strong><span>No accounts, cookies or trackers. Your progress stays in your own browser.</span></li>
      <li><strong>Open source</strong><span>Built with AI assistance. The source is <a href="https://github.com/giovannicallahan/gyrafold" {EXT}>open on GitHub</a>.</span></li>
    </ul>
  </div>
</section>

<section class="section" aria-labelledby="share-n">
  <div class="wrap">
    <h2 id="share-n">Share it</h2>
    <div class="share">
      <img src="/img/qr-brain.svg" width="132" height="132" alt="QR code that opens Gyrafold">
      <div>
        <p>Scan the code with a phone camera, or share the short link:</p>
        <p><code>giovannicallahan.github.io/brain</code> <button class="btn btn-ghost copy-btn" data-copy="https://giovannicallahan.github.io/brain/">Copy link</button></p>
      </div>
    </div>
  </div>
</section>
""")

# ── CogViz ───────────────────────────────────────────────────────────────────
page("projects/cogviz.html", "CogViz Research Studio — plan psychology experiments",
     "A free browser-based planner for psychology experiments: compare designs, plan analyses, simulate what a prediction implies and export a preregistration draft.",
     active="Tools", feedback=True, og_image="/img/og-cogviz.png", body=f"""
<section class="page-hero">
  <div class="wrap split">
    <div>
      <h1>CogViz Research Studio</h1>
      <p class="lede">A planner for psychology experiments. Compare research designs, plan the analysis,
      see what your prediction implies and export the whole plan.</p>
      <div class="actions">
        <a class="btn btn-primary" href="{COGVIZ}" {EXT}>Open CogViz</a>
        <a class="btn btn-ghost" href="#steps">See the steps</a>
      </div>
      <p class="note">Hosted free on Streamlit. If nobody has used it for a while, it can take about a minute
      to wake up.</p>
    </div>
    <figure class="plot flush">
      <canvas class="power" role="img" aria-label="Animated power curve: dots show the share of simulated studies that detect an effect at each sample size, and a curve through them crosses the 80 percent line."></canvas>
      <figcaption><span>Simulation-based power: the share of simulated studies of each size that detect an
      effect of d = 0.5. An illustration of one CogViz tool.</span></figcaption>
    </figure>
  </div>
</section>

<section class="section" id="steps" aria-labelledby="steps-h">
  <div class="wrap">
    <div class="section-head"><h2 id="steps-h">Five steps from question to plan</h2>
      <p>A check mark appears on each step once it holds what the next step needs.</p></div>
    <ol class="steps">
      <li><strong>Question</strong><span>State what you want to find out. A worked example fills every field if you want to see one first.</span></li>
      <li><strong>Design</strong><span>Compare designs side by side, with what each gains and costs.</span></li>
      <li><strong>Analysis</strong><span>Plan the test, and check it fits your variables.</span></li>
      <li><strong>Predictions</strong><span>Simulate data from your predicted means and estimate power.</span></li>
      <li><strong>Plan</strong><span>Export a Markdown plan and a preregistration draft.</span></li>
    </ol>
  </div>
</section>

<section class="section" aria-labelledby="feat-h">
  <div class="wrap">
    <h2 id="feat-h">What's inside</h2>
    <ul class="feature-list">
      <li><strong>Power by simulation</strong><span>From predicted means, a spread and a sample size, CogViz simulates 1,000 studies and reports how often the test reaches p &lt; .05 (Lakens &amp; Caldwell, 2021).</span></li>
      <li><strong>Preregistration draft</strong><span>The plan follows the section order of the OSF Preregistration template, with every missing field marked "To complete".</span></li>
      <li><strong>Sources you can check</strong><span>Each built-in design, analysis and model cites the work it comes from, in APA 7 style with DOI links.</span></li>
      <li><strong>A model library</strong><span>21 models of perception, choice, response time, effort, learning and memory, including signal detection and the drift-diffusion model.</span></li>
      <li><strong>A plan check</strong><span>Each step flags gaps and mismatches, such as a binary outcome paired with a t-test.</span></li>
      <li><strong>Your files, not a server's</strong><span>Save the study as a small file and open it later; the server stores nothing.</span></li>
    </ul>
  </div>
</section>

<section class="section" aria-labelledby="share-c">
  <div class="wrap">
    <h2 id="share-c">Share it</h2>
    <div class="share">
      <img src="/img/qr-cogviz.svg" width="132" height="132" alt="QR code that opens CogViz Research Studio">
      <div>
        <p>Scan the code with a phone camera, or share the short link:</p>
        <p><code>giovannicallahan.github.io/cogviz</code> <button class="btn btn-ghost copy-btn" data-copy="https://giovannicallahan.github.io/cogviz/">Copy link</button></p>
      </div>
    </div>
  </div>
</section>
""")

# ── Contact ──────────────────────────────────────────────────────────────────
page("contact.html", "Contact — Giovanni Callahan",
     "Send Giovanni Callahan a message about research, opportunities, his apps, or just to say hello.",
     active="Contact", body="""
<section class="page-hero">
  <div class="wrap contact-grid">
    <div>
      <h1>Say hello</h1>
      <p class="lede">A question about my research or apps, an opportunity, or just a hello: send a message and
      I'll reply by email.</p>
      <form class="form" data-form="contact" novalidate>
        <input type="hidden" name="_subject" value="New message from your website">
        <div class="field"><label for="c-name">Your name</label><input id="c-name" name="name" type="text" autocomplete="name" required></div>
        <div class="field"><label for="c-email">Your email</label><p class="hint" id="c-email-hint">Used only to reply to you.</p>
          <input id="c-email" name="email" type="email" autocomplete="email" aria-describedby="c-email-hint" required></div>
        <fieldset class="field"><legend>What is it about?</legend>
          <div class="choices">
            <label><input type="radio" name="topic" value="Research or lab opportunity" required> Research or a lab opportunity</label>
            <label><input type="radio" name="topic" value="Question about an app"> A question about an app</label>
            <label><input type="radio" name="topic" value="Collaboration"> Working together</label>
            <label><input type="radio" name="topic" value="Hello"> Just saying hello</label>
            <label><input type="radio" name="topic" value="Other"> Something else</label>
          </div></fieldset>
        <div class="field"><label for="c-msg">Message</label><textarea id="c-msg" name="message" required></textarea></div>
        <div class="hp" aria-hidden="true"><label>Leave this empty <input type="text" name="_gotcha" tabindex="-1" autocomplete="off"></label></div>
        <p class="status-msg" role="status" hidden></p>
        <div><button class="btn btn-primary" type="submit">Send message</button></div>
      </form>
    </div>
    <aside class="aside-box">
      <h2 class="h-small">Other ways</h2>
      <ul>
        <li>Code and projects: <a href="https://github.com/giovannicallahan" rel="noopener noreferrer" target="_blank">GitHub</a></li>
        <li>Found a bug or have an idea for an app? Use the <a href="/feedback.html">feedback form</a>.</li>
      </ul>
      <p class="note">Messages go to my inbox through Formspree, a form service. Your address is used only so I
      can reply.</p>
    </aside>
  </div>
</section>
""")

# ── Feedback ─────────────────────────────────────────────────────────────────
page("feedback.html", "Feedback — Giovanni Callahan",
     "Tell Giovanni Callahan what works and what gets in your way in Gyrafold, CogViz or this website.",
     active=None, body="""
<section class="page-hero">
  <div class="wrap contact-grid">
    <div>
      <h1>Feedback</h1>
      <p class="lede">Found a bug, got stuck, or have an idea? Tell me what happened. Every note gets read,
      and the apps change because of them.</p>
      <form class="form" data-form="feedback" novalidate>
        <input type="hidden" name="_subject" value="New feedback from your website">
        <fieldset class="field"><legend>Which one is it about?</legend>
          <div class="choices">
            <label><input type="radio" name="app" value="Gyrafold" required> Gyrafold</label>
            <label><input type="radio" name="app" value="CogViz"> CogViz</label>
            <label><input type="radio" name="app" value="Website"> This website</label>
          </div></fieldset>
        <fieldset class="field"><legend>How was it to use?</legend>
          <div class="choices scale">
            <label><input type="radio" name="rating" value="1"><b>1</b>Frustrating</label>
            <label><input type="radio" name="rating" value="2"><b>2</b></label>
            <label><input type="radio" name="rating" value="3"><b>3</b>Okay</label>
            <label><input type="radio" name="rating" value="4"><b>4</b></label>
            <label><input type="radio" name="rating" value="5"><b>5</b>Great</label>
          </div></fieldset>
        <div class="field"><label for="f-bad">What got in your way?</label><p class="hint" id="f-bad-hint">Describe what you tried and what happened instead.</p>
          <textarea id="f-bad" name="problem" aria-describedby="f-bad-hint"></textarea></div>
        <div class="field"><label for="f-good">What worked well, or what would you add?</label><textarea id="f-good" name="ideas"></textarea></div>
        <div class="field"><label for="f-device">What were you using?</label>
          <select id="f-device" name="device"><option value="">Choose one</option><option>Phone</option><option>Tablet</option><option>Laptop or desktop</option></select></div>
        <div class="field"><label for="f-email">Your email (optional)</label><p class="hint" id="f-email-hint">Add it only if you would like a reply.</p>
          <input id="f-email" name="email" type="email" autocomplete="email" aria-describedby="f-email-hint"></div>
        <div class="hp" aria-hidden="true"><label>Leave this empty <input type="text" name="_gotcha" tabindex="-1" autocomplete="off"></label></div>
        <p class="status-msg" role="status" hidden></p>
        <div><button class="btn btn-primary" type="submit">Send feedback</button></div>
      </form>
    </div>
    <aside class="aside-box">
      <h2 class="h-small">Helpful details</h2>
      <ul>
        <li>The page or structure you were on</li>
        <li>What you expected, and what you saw</li>
        <li>For Gyrafold, whether it happened on a phone or a computer</li>
      </ul>
      <p class="note">Want a conversation instead? <a href="/contact.html">Send a message</a>.</p>
    </aside>
  </div>
</section>
""")

# ── 404 ──────────────────────────────────────────────────────────────────────
page("404.html", "Page not found — Giovanni Callahan", "This page does not exist.", body="""
<section class="lost">
  <div class="wrap">
    <h1>This page doesn't exist</h1>
    <p class="lede">The link may be mistyped or out of date. These are the places you can go from here:</p>
    <div class="actions">
      <a class="btn btn-primary" href="/">Go to the home page</a>
      <a class="btn btn-ghost" href="https://gyrafold.com/">Open Gyrafold</a>
      <a class="btn btn-ghost" href="/projects/cogviz.html">About CogViz</a>
    </div>
  </div>
</section>
""")


# ── Short links ──────────────────────────────────────────────────────────────
def redirect(path, target, label):
    (ROOT / path).parent.mkdir(parents=True, exist_ok=True)
    (ROOT / path).write_text(f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'unsafe-inline'; base-uri 'none'">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="refresh" content="0; url={target}">
<link rel="canonical" href="{target}">
<title>Opening {label}</title></head>
<body style="font-family:system-ui,sans-serif;background:#eef3f2;color:#13233a;padding:2rem">
<p>Opening {label}. If nothing happens, <a href="{target}">open {label}</a>.</p>
</body></html>
""", encoding="utf-8")
    print("wrote", path)


# ── CompNeuro Study Tool ─────────────────────────────────────────────────────
page("projects/compneuro.html", "CompNeuro Study Tool — learn computational models",
     "A free browser-based guide to 44 computational models of perception, choice, learning and neurons, each with an interactive chart, the equation built up step by step and questions to check yourself.",
     active="Tools", feedback=True, body=f"""
<section class="page-hero">
  <div class="wrap split">
    <div>
      <h1>CompNeuro Study Tool</h1>
      <p class="lede">A guide to 44 computational models of mind and brain, written for someone starting
      from zero and still useful once you know the field. Move a slider and watch what the model predicts.</p>
      <div class="actions">
        <a class="btn btn-primary" href="{COMPNEURO}" {EXT}>Open the study tool</a>
        <a class="btn btn-ghost" href="#inside">See what's inside</a>
      </div>
      <p class="note">Hosted free on Render. If nobody has used it for a while, the first page can take up
      to 30 seconds to load.</p>
    </div>
    <figure class="plot flush">
      <img src="/img/work-compneuro.webp?v=2" width="800" height="500" alt="The signal detection theory page: a sensitivity slider beside a curve of accuracy against signal strength">
      <figcaption><span>The page for signal detection theory. Each slider has a plain-language
      meaning, and the caption under the chart updates as you move it.</span></figcaption>
    </figure>
  </div>
</section>

<section class="section" id="inside" aria-labelledby="inside-h">
  <div class="wrap">
    <h2 id="inside-h">What's inside</h2>
    <ul class="feature-list">
      <li><strong>44 models in 9 families</strong><span>Perception and psychophysics, decision and choice, response time and effort, learning and memory, the drift-diffusion model, neural networks, dynamical systems, Bayesian models and reinforcement learning.</span></li>
      <li><strong>The same page for every model</strong><span>The question it answers, an everyday example, an interactive chart, the equation one step at a time, assumptions and limits, three check-yourself questions and references.</span></li>
      <li><strong>Sliders that explain themselves</strong><span>Each parameter says what it means and what happens to the curve when you raise or lower it, with named presets to try.</span></li>
      <li><strong>A how-to guide per model</strong><span>What the model is for, how to read its chart, three things to try, how it is used in a study and a common mistake.</span></li>
      <li><strong>A 3D view</strong><span>For 17 of the models, the curve is drawn across the whole range of one parameter, with the current setting highlighted.</span></li>
      <li><strong>Beginner and advanced views</strong><span>The advanced view adds derivations, fitting and common variants. A light and a dark theme are built in.</span></li>
    </ul>
  </div>
</section>

<section class="section" aria-labelledby="cv-h">
  <div class="wrap">
    <h2 id="cv-h">Works with CogViz</h2>
    <p>The 17 models it shares with <a href="/projects/cogviz.html">CogViz Research Studio</a> open from
    CogViz's Predictions step, so you can learn a model before you choose it for a study.</p>
  </div>
</section>

<section class="section" aria-labelledby="share-s">
  <div class="wrap">
    <h2 id="share-s">Share it</h2>
    <div class="share">
      <img src="/img/qr-compneuro.svg" width="132" height="132" alt="QR code that opens the CompNeuro Study Tool">
      <div>
        <p>Scan the code with a phone camera, or share the short link:</p>
        <p><code>giovannicallahan.github.io/compneuro</code> <button class="btn btn-ghost copy-btn" data-copy="https://giovannicallahan.github.io/compneuro/">Copy link</button></p>
      </div>
    </div>
  </div>
</section>
""")

redirect("brain/index.html", NEUROAPP, "Gyrafold")
redirect("projects/neuroapp.html", "/projects/gyrafold.html", "Gyrafold")
# Old NeuroApp addresses (the app was renamed Gyrafold)
for _old in ("index.html", "atlas-viewer.html", "neuron.html", "imaging.html"):
    redirect("neuroapp/" + _old, NEUROAPP + ("" if _old == "index.html" else _old), "Gyrafold")
redirect("cogviz/index.html", COGVIZ, "CogViz Research Studio")
redirect("compneuro/index.html", COMPNEURO, "CompNeuro Study Tool")

(ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
urls = ["/", "/projects/", "/projects/gyrafold.html", "/about.html", "/experiment.html", "/projects/cogviz.html", "/projects/compneuro.html", "/projects/vector-guild.html", "/vector-guild/", "/contact.html", "/feedback.html"]
(ROOT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                                  + "".join(f"  <url><loc>{SITE}{u}</loc></url>\n" for u in urls) + "</urlset>\n")
print("wrote robots.txt, sitemap.xml")
