import reflex as rx

from .data import EMAIL, EXPERIENCE, GITHUB, LINKEDIN, PHONE, PROJECTS, SKILLS, SUMMARY


def link(label, href, cls="text-link", external=False):
    return rx.link(
        label,
        href=href,
        class_name=cls,
        is_external=external,
    )


def nav():
    return rx.box(
        link("Dev", "/#top", "logo"),
        rx.el.nav(
            *[link(label, "/#" + anchor) for label, anchor in (
                ("Home", "top"), ("Skills", "skills"), ("About", "about"),
                ("Projects", "work"), ("Contact", "contact"),
            )],
            class_name="navlinks",
        ),
        rx.box(
            link("GitHub ↗", GITHUB, "nav-tool github-nav", True),
            link("LinkedIn ↗", LINKEDIN, "nav-tool", True),
            rx.dialog.root(
                rx.dialog.trigger(
                    rx.el.button(
                        "Menu",
                        rx.icon("menu", size=16, aria_hidden=True),
                        type="button",
                        class_name="pill menu-button",
                    ),
                    as_child=True,
                ),
                rx.dialog.content(
                    rx.box(
                        rx.dialog.title("Menu", class_name="menu-title"),
                        rx.dialog.close(
                            rx.el.button(
                                rx.icon("x", size=21, aria_hidden=True),
                                aria_label="Close menu",
                                type="button",
                                class_name="menu-dismiss",
                            ),
                            as_child=True,
                        ),
                        class_name="overlay-header",
                    ),
                    rx.dialog.description("Portfolio sections", class_name="visually-hidden"),
                    rx.el.nav(
                        *[
                            rx.dialog.close(
                                rx.link(
                                    rx.icon(icon, size=19, aria_hidden=True),
                                    label,
                                    rx.icon("arrow-up-right" if external else "arrow-right",
                                            size=18, aria_hidden=True),
                                    href=destination,
                                    is_external=external,
                                    class_name="menu-link",
                                    style={"--order": str(index)},
                                ),
                                as_child=True,
                            )
                            for index, (label, destination, icon, external) in enumerate((
                                ("Home", "/#top", "house", False),
                                ("Skills", "/#skills", "code", False),
                                ("About", "/#about", "user", False),
                                ("Projects", "/#work", "layers", False),
                                ("Contact", "/#contact", "mail", False),
                                ("LinkedIn", LINKEDIN, "briefcase", True),
                                ("GitHub", GITHUB, "git-branch", True),
                            ))
                        ],
                        aria_label="Portfolio sections",
                        class_name="menu-links",
                    ),
                    class_name="portfolio-overlay portfolio-menu",
                ),
            ),
            class_name="nav-tools",
        ),
        class_name="nav",
    )


def code_preview():
    lines = (
        'name = "Dev Hajariwala"',
        'role = "Full Stack Developer"',
        'print(f"{name} · {role}")',
    )
    return rx.box(
        rx.box(rx.el.span(), "profile.py", class_name="editor-bar"),
        *[
            rx.el.code(
                line,
                style={"--chars": str(len(line))},
            )
            for line in lines
        ],
        rx.el.samp("Dev Hajariwala · Full Stack Developer"),
        class_name="code-preview",
        aria_hidden=True,
    )


def hero():
    return rx.box(
        rx.box(
            rx.text(
                "Software Engineer | Full Stack Developer",
                class_name="eyebrow",
            ),
            rx.heading(
                "Dev ",
                rx.text(
                    "Hajariwala",
                    as_="span",
                    class_name="gradient",
                ),
                class_name="hero-title",
            ),
            rx.text(
                "Gandhinagar, Gujarat",
                class_name="intro",
            ),
            rx.box(
                link(
                    "View projects ↗",
                    "#work",
                    "primary",
                ),
                link(
                    "Resume",
                    "/resume.pdf",
                    "pill",
                    True,
                ),
                class_name="actions",
            ),
            class_name="hero-copy",
        ),
        rx.box(
            rx.el.canvas(id="particle-knot", aria_hidden=True),
            rx.box(
                rx.image(
                    src="/images/profile.png",
                    alt="Dev Hajariwala",
                    class_name="portrait-photo",
                ),
                class_name="portrait-frame",
            ),
            code_preview(),
            class_name="sculpture",
        ),
        rx.script(src="/motion.js"),
        class_name="hero",
    )


def visual(p):
    return rx.box(
        rx.image(src=f"/images/covers/{p['slug']}.svg", alt="", class_name="cover-art"),
        class_name="project-visual",
        aria_hidden=True,
    )


def source_links(p):
    if "repo" not in p:
        return []
    return [link("View on GitHub ↗", f"{GITHUB}/{p['repo']}", "pill", True)]


def card(p, i):
    return rx.el.a(
        visual(p),
        rx.box(
            rx.text(f"{i + 1:02} / {len(PROJECTS):02}   ↗", as_="span", class_name="card-index"),
            rx.text(p["title"], as_="span", class_name="card-title"),
            rx.text(p["role"], as_="span", class_name="preview-category"),
            class_name="card-body",
        ),
        href="/work/" + p["slug"],
        class_name="project-card",
    )

def projects_section():
    return rx.box(
        rx.heading("Key Projects", class_name="section-title"),
        rx.box(
            *[
                rx.box(
                    card(p, i),
                    class_name="deck-slot",
                    style={"--index": str(i)},
                )
                for i, p in enumerate(PROJECTS)
            ],
            class_name="project-grid",
        ),
        id="work",
        class_name="section portfolio-projects",
    )


def experience_section():
    return rx.box(
        *[
            rx.box(
                rx.box(
                    rx.text(date, class_name="eyebrow"),
                    rx.box(
                        rx.heading(title, size="5"),
                        rx.text(company, class_name="action"),
                        *[rx.text(point, class_name="muted") for point in summary],
                    ),
                    class_name="timeline",
                ),
                class_name="deck-slot",
                style={"--index": str(index)},
            )
            for index, (date, title, company, summary) in enumerate(EXPERIENCE)
        ],
        class_name="career-track",
    )


def skills_section():
    skill_icons = {
        ".NET Core": "layers", "C#": "hash", "ASP.NET Core Web API": "server",
        "Angular": "triangle", "React": "atom", "Python": "terminal",
        "TypeScript": "file-code", "JavaScript": "braces", "Java": "coffee",
        "HTML5": "code", "CSS3": "palette",
        "AWS (Lambda, S3, DynamoDB)": "cloud", "Docker": "container",
        "Apache Kafka": "workflow", "Microservices": "boxes", "RESTful APIs": "network",
        "Next.js": "globe", "Spring Boot": "leaf", "FastAPI": "zap",
        "Microsoft SQL Server": "server", "PostgreSQL": "database", "MongoDB": "leaf",
        "MySQL": "table", "Azure Cosmos DB": "orbit", "SQLite": "hard-drive",
        "Git": "git-branch", "Bitbucket": "git-merge", "Postman": "send",
        "Model Context Protocol (MCP)": "plug", "ChatGPT API": "bot",
        "Agile/Scrum": "repeat", "Tailwind CSS": "wind", "Bootstrap": "layout-grid",
    }
    return rx.box(
        rx.heading("Technical Skills", class_name="section-title"),
        rx.tabs.root(
            rx.tabs.list(
                *[
                    rx.tabs.trigger(category, value=category, class_name="tech-tab")
                    for category in SKILLS
                ],
                aria_label="Technology categories",
                class_name="tech-picker",
            ),
            *[
                rx.tabs.content(
                    *[
                        rx.box(
                            rx.icon(skill_icons[skill], size=24, aria_hidden=True),
                            rx.text(skill),
                            class_name="tech-tile",
                        )
                        for skill in skills
                    ],
                    value=category,
                    class_name="tech-grid",
                )
                for category, skills in SKILLS.items()
            ],
            default_value=next(iter(SKILLS)),
            class_name="tech-browser",
        ),
        id="skills",
        class_name="section tech-section",
    )


def education_section():
    return rx.box(
        rx.heading("Education", class_name="section-title"),
        rx.box(
            rx.heading("Bachelor of Engineering (B.E.) in Computer Engineering", size="5"),
            rx.text("LDRP Institute of Technology and Research (LDRP-ITR), Gandhinagar", class_name="action"),
            rx.text("August 2022 – April 2026", class_name="muted"),
            rx.text("CGPA: 8.49 / 10.0", class_name="eyebrow"),
            class_name="skill degree-card",
        ),
        rx.heading("Certifications & Languages", class_name="section-title"),
        rx.box(
            rx.text("NPTEL – Python for Data Science", class_name="action"),
            rx.text("Google – Fundamentals of Digital Marketing", class_name="action"),
            rx.text("English (Professional), Hindi (Fluent), Gujarati (Native)", class_name="muted"),
            class_name="skill credentials-card",
        ),
        class_name="qualifications",
    )


def about_section():
    return rx.box(
        rx.heading("Professional Experience", class_name="section-title"),
        rx.box(experience_section(), education_section(), class_name="experience-content"),
        id="about",
        class_name="section portfolio-about",
    )


def contact_section():
    return rx.box(
        rx.heading("Contact", class_name="section-title"),
        rx.box(
            link(EMAIL, f"mailto:{EMAIL}"),
            link(PHONE, "tel:" + PHONE.replace(" ", "")),
            link("LinkedIn ↗", LINKEDIN, "primary", True),
            link("GitHub ↗", GITHUB, "primary", True),
            class_name="resume-contact",
        ),
        id="contact",
        class_name="section portfolio-contact",
    )


def footer():
    return rx.box(
        rx.text("Dev Hajariwala"),
        link("Back to top ↑", "#top"),
        class_name="footer",
    )


def home():
    return rx.box(
        nav(),
        hero(),
        rx.box(
            rx.box(
                rx.heading("Professional Summary", class_name="section-title"),
                rx.text(SUMMARY, class_name="intro"),
                class_name="section resume-summary",
            ),
            skills_section(),
            about_section(),
            projects_section(),
            contact_section(),
            footer(),
            class_name="portfolio-scroll-stage",
        ),
        id="top",
        class_name="site portfolio-home",
    )


def detail(p, i):
    def page():
        previous = PROJECTS[i - 1]
        following = PROJECTS[(i + 1) % len(PROJECTS)]
        return rx.box(
            nav(),
            rx.box(
                rx.box(
                    link("← All projects", "/#work"),
                    rx.text(f"{i + 1:02} / {len(PROJECTS):02}"),
                    class_name="case-index",
                ),
                rx.text(p["role"], class_name="eyebrow"),
                rx.heading(p["title"], as_="h1", class_name="detail-title"),
                rx.text(p["points"][0], class_name="intro"),
                visual(p),
                rx.box(
                    rx.heading("Project overview", class_name="subhead"),
                    *[rx.text(point, class_name="intro") for point in p["points"][1:]],
                    *source_links(p),
                    class_name="case-summary",
                ),
                rx.box(
                    rx.heading("Technology", class_name="subhead"),
                    rx.box(
                        *[
                            rx.text(tech.strip(), class_name="chip", style={"--order": str(index)})
                            for index, tech in enumerate(p["tech"].split(","))
                        ],
                        class_name="chips",
                    ),
                    class_name="case-stack",
                ),
                rx.el.nav(
                    *[
                        rx.link(
                            rx.el.span(label, class_name="eyebrow"),
                            rx.el.span(project["title"], class_name="next-link"),
                            href="/work/" + project["slug"],
                        )
                        for label, project in (("← Previous", previous), ("Next →", following))
                    ],
                    aria_label="Browse projects",
                    class_name="next",
                ),
                class_name="section detail",
            ),
            footer(),
            id="top",
            class_name="site case-page",
        )
    return page


app = rx.App(
    stylesheets=[
        "/style.css",
        "/projects.css",
        "/studio.css",
        "/motion.css",
    ],
    theme=rx.theme(
        appearance="dark",
        accent_color="violet",
    ),
)


app.add_page(
    home,
    route="/",
    title="Dev Hajariwala | Software Engineer",
    description=SUMMARY,
)


for i, p in enumerate(PROJECTS):
    app.add_page(
        detail(p, i),
        route="/work/" + p["slug"],
        title=p["title"] + " | Dev Hajariwala",
        description=p["points"][0],
    )
