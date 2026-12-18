"""Pure Python HTML renderer for Chethan N Shetty's 3D Lilac & Violet portfolio (zero JS)."""

from html import escape

from portfolio.data import (
    PORTFOLIO,
    ExperienceItem,
    PortfolioData,
    Project,
)


def _e(value: str) -> str:
    """Escape text for safe HTML embedding."""
    return escape(value, quote=True)


def _render_floating_nav(data: PortfolioData, photo_href: str) -> str:
    return f"""
    <header class="float-nav-wrap">
      <div class="container float-nav">
        <a href="#top" class="glass-pill brand-pill" aria-label="{_e(data.name)} Home">
          <img src="{_e(photo_href)}" alt="{_e(data.name)}" class="nav-avatar" width="28" height="28">
          <span>{_e(data.name)}</span>
        </a>

        <nav class="glass-pill nav-center" aria-label="Primary navigation">
          <a href="#experience">Experience</a>
          <a href="#work">Work</a>
          <a href="#lab">Lab</a>
          <a href="#education">Education</a>
          <a href="#certifications">Certs</a>
          <a href="#skills">Skills</a>
        </nav>

        <a class="glass-pill nav-cta" href="mailto:{_e(data.email)}">
          <span>Say hello</span>
          <span class="arrow-circle dark-circle" aria-hidden="true">&#8599;</span>
        </a>
      </div>
    </header>
    """


def _render_hero(data: PortfolioData, photo_href: str) -> str:
    return f"""
    <section id="top" class="hero-sky">
      <div class="micro-grid" aria-hidden="true"></div>

      <div class="container hero-stage">
        <div class="hero-display-wrap">
          <div class="hero-mega-word" aria-label="AI systems, Python and LLM workflows">
            <span class="hero-phrase hero-phrase-one">AI SYSTEMS</span>
            <span class="hero-phrase hero-phrase-two">PYTHON BUILT</span>
            <span class="hero-phrase hero-phrase-three">LLM WORKFLOWS</span>
            <span class="hero-phrase hero-phrase-four">DATA TO DECISIONS</span>
          </div>

          <div class="hero-scene-backdrop" aria-hidden="true"></div>
          <div class="orb-scene" aria-hidden="true">
            <div class="orb-halo"></div>
            <div class="gyro-ring ring-a"></div>
            <div class="gyro-ring ring-b"></div>
            <div class="glass-sphere">
              <div class="sphere-refract"></div>
              <div class="sphere-rim"></div>
              <div class="sphere-gloss"></div>
              <div class="sphere-mint-spark"></div>
            </div>
          </div>
        </div>

        <div class="hero-meta-bar">
          <div class="hero-meta-left">
            <p class="meta-strong">{_e(data.headline)}</p>
            <p class="meta-sub">
              <span class="mint-dot" aria-hidden="true"></span>
              Based in {_e(data.location)} &middot; {_e(data.availability)}
            </p>
          </div>
          <div class="hero-meta-right">
            <div class="meta-year-block">
              <span class="meta-label">Graduation</span>
              <span class="meta-val">B.E. &apos;26</span>
            </div>
            <a href="#alive" class="scroll-circle-btn" aria-label="Scroll to introduction">&#8595;</a>
          </div>
        </div>
      </div>

      <!-- Sky-to-Space Transition Intro -->
      <div id="alive" class="hero-space-band">
        <div class="star-specks" aria-hidden="true"></div>
        <div class="container alive-grid">
          <div class="alive-left">
            <div class="alive-kicker">
              <span class="w-thin">AI &amp; ML</span> <span class="w-bold">SYSTEMS</span>
            </div>
            <h1 class="serif-accent">
              that learn<span class="mint-period">.</span>
            </h1>
            <p class="alive-summary">{_e(data.summary)}</p>
            <div class="alive-actions">
              <a class="pill-btn btn-white" href="#experience">
                <span>See experience</span>
                <span class="arrow-circle mint-circle" aria-hidden="true">&#8599;</span>
              </a>
              <a class="pill-btn btn-dark-glass" href="#work">
                <span>View projects</span>
                <span class="arrow-circle white-circle" aria-hidden="true">&#8599;</span>
              </a>
            </div>
          </div>

          <div class="alive-right">
            <div class="portrait-3d-card">
              <div class="portrait-3d-inner">
                <img
                  src="{_e(photo_href)}"
                  alt="{_e(data.name)} Portrait"
                  class="portrait-3d-img"
                  width="320"
                  height="320"
                >
                <div class="portrait-3d-footer">
                  <span class="status-chip"><span class="mint-dot"></span> Open to remote work</span>
                  <a href="{_e(data.github_url)}" target="_blank" rel="noopener noreferrer" class="mini-gh-link">
                    @{_e(data.github_username)} &#8599;
                  </a>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>
    """


def _render_experience_item(item: ExperienceItem, index: int) -> str:
    years = ("2025–26", "INTERN", "QA LEAD")
    tag_year = years[index] if index < len(years) else item.period
    bullets = "\n".join(f"<li>{_e(b)}</li>" for b in item.bullets)
    return f"""
    <article class="exp-row exp-row-light">
      <div class="exp-year-col">
        <span class="exp-num-tag on-light">{_e(tag_year)}</span>
        <span class="exp-period on-light-muted">{_e(item.period)}</span>
      </div>
      <div class="exp-body-col">
        <div class="exp-title-line">
          <h3>{_e(item.role)}</h3>
          <span class="tag-pill">{_e(item.kind)}</span>
        </div>
        <p class="exp-org on-light-muted">{_e(item.organization)} &middot; {_e(item.location)}</p>
        <ul class="exp-list on-light-list">
          {bullets}
        </ul>
      </div>
    </article>
    """


def _render_experience_section(data: PortfolioData) -> str:
    rows = "\n".join(
        _render_experience_item(item, idx) for idx, item in enumerate(data.experience)
    )
    return f"""
    <section id="experience" class="section-lilac">
      <div class="micro-grid" aria-hidden="true"></div>
      <div class="container">
        <div class="section-top-bar">
          <h2 class="display-split on-light">
            <span class="w-thin">EXPERIEN</span><span class="w-bold">CE</span>
          </h2>
          <span class="status-chip chip-light"><span class="mint-dot"></span> AI, Python &amp; Data Quality</span>
        </div>
        <div class="exp-table exp-table-light">
          {rows}
        </div>
      </div>
    </section>
    """


def _render_work_visual(index: int) -> str:
    """Pure CSS 3D isometric & telemetry visuals inspired by the Dribbble work deck."""
    if index == 0:
        return """
        <div class="work-visual wv-lilac" aria-hidden="true">
          <div class="iso-stage">
            <div class="iso-plane plane-1"><span>QUERY</span></div>
            <div class="iso-plane plane-2"><span>LLM AGENT</span></div>
            <div class="iso-plane plane-3"><span>FASTAPI + DB</span></div>
          </div>
        </div>
        """
    if index == 1:
        return """
        <div class="work-visual wv-mint" aria-hidden="true">
          <div class="wv-hud-tag"><span class="mint-dot"></span> VITALS TELEMETRY</div>
          <svg viewBox="0 0 360 150" class="wv-svg">
            <polyline
              points="0,85 52,85 68,85 80,46 92,118 104,26 116,102 128,85 186,85 202,85 214,54 226,112 238,32 250,98 262,85 360,85"
              class="wv-ecg-bg"
            />
            <polyline
              points="0,85 52,85 68,85 80,46 92,118 104,26 116,102 128,85 186,85 202,85 214,54 226,112 238,32 250,98 262,85 360,85"
              class="wv-ecg-live"
            />
          </svg>
        </div>
        """
    return """
    <div class="work-visual wv-violet" aria-hidden="true">
      <div class="wv-hud-tag">ISIC CNN &middot; ~93% ACC</div>
      <div class="cube-3d-wrap">
        <div class="cube-3d">
          <div class="face f-front">CNN</div>
          <div class="face f-back">93%</div>
          <div class="face f-right">CV</div>
          <div class="face f-left">CAM</div>
          <div class="face f-top">RES50</div>
          <div class="face f-bottom">ML</div>
        </div>
      </div>
    </div>
    """


def _render_project_card(project: Project, index: int, total: int) -> str:
    tags = "\n".join(f'<span class="tag-pill">{_e(item)}</span>' for item in project.stack)
    bullets = "\n".join(f"<li>{_e(b)}</li>" for b in project.bullets)
    num = f"{index + 1:02d}/{total:02d}"
    card_theme = "work-card-light" if index == 0 else "work-card-dark"
    btn_cls = "btn-dark" if index == 0 else "btn-white"
    return f"""
    <article class="work-card {card_theme}">
      <div class="work-card-copy">
        <div class="work-card-meta">
          <span class="card-index">{num}</span>
          <span class="card-cat">{_e(project.category)}</span>
        </div>
        <h3>{_e(project.title)}</h3>
        <p class="work-sub">{_e(project.subtitle)}</p>
        <ul class="work-bullets">
          {bullets}
        </ul>
        <details class="work-arch">
          <summary>Architecture note</summary>
          <p>{_e(project.architecture_note)}</p>
        </details>
        <div class="tag-row">{tags}</div>
        <a class="pill-btn {btn_cls}" href="{_e(project.github_url)}" target="_blank" rel="noopener noreferrer">
          <span>View repository</span>
          <span class="arrow-circle mint-circle" aria-hidden="true">&#8599;</span>
        </a>
      </div>
      {_render_work_visual(index)}
    </article>
    """


def _render_work_section(data: PortfolioData) -> str:
    total = len(data.projects)
    cards = "\n".join(
        _render_project_card(p, i, total) for i, p in enumerate(data.projects)
    )
    return f"""
    <section id="work" class="section-dark">
      <div class="star-specks" aria-hidden="true"></div>
      <div class="container">
        <div class="section-top-bar">
          <h2 class="display-split">
            <span class="w-thin">SELECTED</span> <span class="w-bold">WORK</span>
          </h2>
          <div class="progress-indicator" aria-hidden="true">
            <span>01/{total:02d}</span>
            <span class="progress-rail"><span class="progress-fill"></span></span>
            <span>{total:02d}/{total:02d}</span>
          </div>
        </div>
        <div class="work-stack">
          {cards}
        </div>
      </div>
    </section>
    """


def _render_lab_section(data: PortfolioData) -> str:
    return """
    <section id="lab" class="section-lilac">
      <div class="micro-grid" aria-hidden="true"></div>
      <div class="container">
        <div class="section-top-bar">
          <h2 class="display-split on-light">
            <span class="w-thin">THE</span> <span class="w-bold">LAB</span>
          </h2>
          <span class="status-chip chip-light"><span class="mint-dot"></span> Interactive Systems</span>
        </div>

        <div class="lab-grid">
          <article class="lab-card lab-light">
            <div class="lab-head">
              <span class="lab-badge">01 &middot; Lab</span>
              <span class="lab-state">&#9670; AGNOSTIC</span>
            </div>
            <h3>SUBSTRATE &amp; ROUTING</h3>
            <p class="lab-sub">LLM-agnostic FastAPI service layer &amp; PostgreSQL state persistence.</p>
            <div class="matrix-ui">
              <div class="matrix-row">
                <span class="mx-key">INPUT</span>
                <span class="mx-val">Natural Language Query</span>
              </div>
              <div class="matrix-row">
                <span class="mx-key">ROUTER</span>
                <span class="mx-val mx-mint">Agent Intent Classifier</span>
              </div>
              <div class="matrix-row">
                <span class="mx-key">PERSIST</span>
                <span class="mx-val">SQLAlchemy &rarr; PostgreSQL</span>
              </div>
            </div>
          </article>

          <article class="lab-card lab-dark">
            <div class="lab-head">
              <span class="lab-badge badge-dark">02 &middot; Lab</span>
              <span class="lab-state state-mint"><span class="mint-dot"></span> ACTIVE</span>
            </div>
            <h3>NEURAL CORE <span class="serif-inline">telemetry</span></h3>
            <div class="hud-stage" aria-hidden="true">
              <div class="hud-ring hr-1"></div>
              <div class="hud-ring hr-2"></div>
              <div class="hud-ring hr-3"></div>
              <div class="hud-core"></div>
            </div>
            <div class="hud-readouts">
              <div><span class="hr-num">~93%</span><span class="hr-lbl">CNN ACC</span></div>
              <div><span class="hr-num">7.5</span><span class="hr-lbl">CGPA</span></div>
              <div><span class="hr-num">03</span><span class="hr-lbl">AI REPOS</span></div>
              <div><span class="hr-num">0ms</span><span class="hr-lbl">JS LOAD</span></div>
            </div>
          </article>
        </div>
      </div>
    </section>
    """


def _render_education_section(data: PortfolioData) -> str:
    edu = data.education[0]
    langs = " &middot; ".join(_e(l) for l in data.spoken_languages)
    return f"""
    <section id="education" class="section-dark">
      <div class="star-specks" aria-hidden="true"></div>
      <div class="container">
        <div class="section-top-bar">
          <h2 class="display-split">
            <span class="w-thin">EDU</span><span class="w-bold">CATION</span>
          </h2>
          <span class="status-chip"><span class="mint-dot"></span> {_e(edu.period)}</span>
        </div>

        <article class="edu-hero-card">
          <div class="edu-main">
            <span class="card-cat">Undergraduate Degree</span>
            <h3>{_e(edu.degree)}</h3>
            <p class="edu-inst">{_e(edu.institution)}</p>
            <p class="edu-langs">Languages: {langs}</p>
          </div>
          <div class="edu-score-box">
            <span class="edu-score-num">{_e(edu.score.split()[0])}</span>
            <span class="edu-score-lbl">CGPA</span>
          </div>
        </article>
      </div>
    </section>
    """


def _render_certifications_section(data: PortfolioData) -> str:
    cards: list[str] = []
    for idx, cert in enumerate(data.certifications):
        num = f"{idx + 1:02d}"
        cards.append(
            f"""
            <article class="cert-card">
              <span class="cert-num">{num}</span>
              <h3>{_e(cert)}</h3>
              <span class="cert-verified"><span class="mint-dot"></span> Verified</span>
            </article>
            """
        )
    cards_html = "\n".join(cards)
    return f"""
    <section id="certifications" class="section-lilac">
      <div class="micro-grid" aria-hidden="true"></div>
      <div class="container">
        <div class="section-top-bar">
          <h2 class="display-split on-light">
            <span class="w-thin">CERTIFI</span><span class="w-bold">CATIONS</span>
          </h2>
          <span class="card-index on-light">{len(data.certifications):02d} CREDENTIALS</span>
        </div>
        <div class="certs-grid">
          {cards_html}
        </div>
      </div>
    </section>
    """


def _render_skills_section(data: PortfolioData) -> str:
    marquee_tokens = (
        ("PYTHON", False),
        ("FASTAPI", True),
        ("TENSORFLOW", False),
        ("POSTGRESQL", True),
        ("OPENCV", False),
        ("LLM AGENTS", True),
        ("DOCKER", False),
        ("GRAD-CAM", True),
    )
    marquee_html = "\n".join(
        f'<span class="mq-word {"mq-solid" if solid else "mq-outline"}">{w}</span>'
        for w, solid in marquee_tokens
    )

    ai_chips = "\n".join(
        f'<span class="skill-pill skill-pill-dark">{_e(s)}</span>'
        for g in data.skills
        if g.category in ("AI & Machine Learning", "LLM & Agents")
        for s in g.items
    )
    be_chips = "\n".join(
        f'<span class="skill-pill skill-pill-dark">{_e(s)}</span>'
        for g in data.skills
        if g.category in ("Languages", "Backend & APIs", "Data & Quality")
        for s in g.items
    )
    ops_chips = "\n".join(
        f'<span class="skill-pill skill-pill-dark">{_e(s)}</span>'
        for g in data.skills
        if g.category in ("Frontend & Web", "DevOps, Platforms & Tools")
        for s in g.items
    )

    return f"""
    <section id="skills" class="section-dark">
      <div class="star-specks" aria-hidden="true"></div>
      <div class="container">
        <div class="section-top-bar">
          <h2 class="display-split">
            <span class="w-thin">SKIL</span><span class="w-bold">LS</span>
          </h2>
          <span class="card-index">03 STACKS</span>
        </div>
      </div>

      <!-- Kinetic Hollow / Solid Marquee -->
      <div class="kinetic-marquee" aria-hidden="true">
        <div class="km-track">
          <div class="km-group">{marquee_html}</div>
          <div class="km-group">{marquee_html}</div>
        </div>
      </div>

      <!-- CSS-Only Interactive Stack Selector -->
      <div class="container skills-selector">
        <input type="radio" name="skill-tab" id="sk-ai" class="tab-radio" checked>
        <input type="radio" name="skill-tab" id="sk-be" class="tab-radio">
        <input type="radio" name="skill-tab" id="sk-ops" class="tab-radio">

        <div class="skill-tabs-bar" role="tablist" aria-label="Skill categories">
          <label for="sk-ai" class="sk-tab sk-tab-dark sk-t1">01 / AI, ML &amp; AGENTS</label>
          <label for="sk-be" class="sk-tab sk-tab-dark sk-t2">02 / PYTHON, BACKEND &amp; DATA</label>
          <label for="sk-ops" class="sk-tab sk-tab-dark sk-t3">03 / DEVOPS, TOOLS &amp; WEB</label>
        </div>

        <div class="skill-panels">
          <div class="sk-panel sk-panel-dark sp-1">{ai_chips}</div>
          <div class="sk-panel sk-panel-dark sp-2">{be_chips}</div>
          <div class="sk-panel sk-panel-dark sp-3">{ops_chips}</div>
        </div>
      </div>

      <!-- 4-Column Tall-Numeral Metrics Bar -->
      <div class="container metrics-bar metrics-bar-dark">
        <div class="metric-item">
          <div class="metric-num on-dark-num">~93%</div>
          <div class="metric-lbl on-dark-lbl">ISIC Skin Lesion CNN Accuracy</div>
        </div>
        <div class="metric-item">
          <div class="metric-num on-dark-num">03</div>
          <div class="metric-lbl on-dark-lbl">End-to-End AI &amp; FastAPI Repos</div>
        </div>
        <div class="metric-item">
          <div class="metric-num on-dark-num">2026</div>
          <div class="metric-lbl on-dark-lbl">B.E. AI &amp; ML Graduation</div>
        </div>
        <div class="metric-item">
          <div class="metric-num on-dark-num">100%</div>
          <div class="metric-lbl on-dark-lbl">Python Powered &middot; Zero JS</div>
        </div>
      </div>
    </section>
    """


def _render_contact_footer(data: PortfolioData) -> str:
    return f"""
    <section id="contact" class="contact-lilac">
      <div class="micro-grid" aria-hidden="true"></div>
      <div class="container contact-box">
        <div class="contact-kicker">
          <span class="w-thin">LET&apos;S BUILD</span> <span class="w-bold">SOMETHING</span>
        </div>
        <h2 class="serif-accent on-light">
          sharp<span class="mint-period">.</span>
        </h2>
        <p class="contact-sub">
          Open to remote AI/ML, Python development, and LLM integration roles.
        </p>
        <div class="contact-actions">
          <a class="pill-btn btn-dark" href="mailto:{_e(data.email)}">
            <span>Write to me</span>
            <span class="arrow-circle mint-circle" aria-hidden="true">&#8599;</span>
          </a>
          <a class="pill-btn btn-ghost-light" href="{_e(data.github_url)}" target="_blank" rel="noopener noreferrer">
            <span>GitHub</span>
            <span class="arrow-circle dark-circle" aria-hidden="true">&#8599;</span>
          </a>
          <a class="pill-btn btn-ghost-light" href="tel:{_e(data.phone)}">
            <span>{_e(data.phone)}</span>
          </a>
        </div>
      </div>
    </section>

    <footer class="site-footer">
      <div class="container footer-row">
        <span>&copy; 2026 {_e(data.name)} &middot; {_e(data.email)}</span>
        <div class="footer-links">
          <a href="{_e(data.github_url)}" target="_blank" rel="noopener noreferrer">GitHub &#8599;</a>
          <a href="#top">Back to top &uarr;</a>
        </div>
      </div>
    </footer>
    """


def render_portfolio(
    data: PortfolioData = PORTFOLIO,
    css_href: str = "styles.css",
    photo_href: str = "profile.jpg",
) -> str:
    """Render the complete 3D Lilac/Violet portfolio HTML document (zero JavaScript)."""
    description = (
        f"{data.name} - {data.headline}. FastAPI backends, computer vision, "
        "time-series anomaly detection, and LLM agent integration."
    )
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{_e(data.name)} | AI &amp; Machine Learning, Python &amp; LLM Systems</title>
  <meta name="description" content="{_e(description)}">
  <meta property="og:title" content="{_e(data.name)} | AI &amp; Machine Learning, Python &amp; LLM Systems">
  <meta property="og:description" content="{_e(description)}">
  <meta property="og:type" content="website">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@200;300;700;800&family=Instrument+Serif:ital@1&family=Plus+Jakarta+Sans:wght@400;500;600;700&family=JetBrains+Mono:wght@500;600&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="{_e(css_href)}">
</head>
<body>
  {_render_floating_nav(data, photo_href)}
  <main>
    {_render_hero(data, photo_href)}
    {_render_experience_section(data)}
    {_render_work_section(data)}
    {_render_lab_section(data)}
    {_render_education_section(data)}
    {_render_certifications_section(data)}
    {_render_skills_section(data)}
  </main>
  {_render_contact_footer(data)}
</body>
</html>
"""


def render_not_found(data: PortfolioData = PORTFOLIO, css_href: str = "styles.css") -> str:
    """Render a minimal static 404 page."""
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Page Not Found | {_e(data.name)}</title>
  <link rel="stylesheet" href="{_e(css_href)}">
</head>
<body class="not-found-body">
  <main class="container not-found-card">
    <span class="tag-pill">404</span>
    <h1>Page not found</h1>
    <p>The page you requested does not exist on {_e(data.name)}&apos;s portfolio.</p>
    <a class="pill-btn btn-dark" href="./">Return Home</a>
  </main>
</body>
</html>
"""
