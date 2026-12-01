
import reflex as rx
from pathlib import Path

from .data import (
    PROJECTS,
    SKILLS,
    EXPERIENCE,
    GITHUB,
    EMAIL,
)

# ==========================================
# PROJECT IMAGES
# ==========================================

ASSETS_DIR = Path(__file__).resolve().parents[1] / "assets"

PROJECT_IMAGES = {
    "IDX": "onesaas-idx.svg",
    "LEGACY": "onesaas-legacy.svg",
    "SYNC": "ticketsync.svg",
    "AI": "bus-booking.svg",
    "VISION": "traffic.svg",
    "MOVIES": "movies.svg",
    "PY": "python.svg",
    "ML": "codsoft.svg",
}


def get_project_image(p):

    filename = PROJECT_IMAGES.get(
        str(p[7]).strip().upper(),
        f"{p[0]}.jpg",
    )

    image_file = ASSETS_DIR / "images" / filename

    if image_file.is_file():
        return f"/images/{filename}"

    return None


# ==========================================
# COMMON LINK COMPONENT
# ==========================================

def link(label, href, cls="text-link", external=False):

    return rx.link(
        label,
        href=href,
        class_name=cls,
        is_external=external,
    )


# ==========================================
# NAVBAR
# ==========================================

def nav():

    return rx.box(

        link("Dev Hajariwala", "/", "logo"),

        rx.box(
            link("GitHub", GITHUB, "nav-tool", True),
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
                        rx.dialog.title("Menu", class_name="visually-hidden"),
                        rx.dialog.close(
                            rx.el.button("Close", type="button", class_name="pill menu-button"),
                            as_child=True,
                        ),
                        class_name="overlay-header",
                    ),
                    rx.dialog.description("Portfolio sections", class_name="visually-hidden"),
                    rx.el.nav(
                        *[
                            rx.dialog.close(link(label, destination, "menu-link"), as_child=True)
                            for label, destination in (
                                ("Home", "/#top"), ("About", "/#about"),
                                ("Skills", "/#skills"), ("Projects", "/#work"),
                                ("Contact", "/#contact"), ("GitHub", GITHUB),
                            )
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


# ==========================================
# 3D PIXEL AVATAR
# ==========================================

def orbital():
    return rx.box(
        rx.box(
            rx.box(class_name="avatar-floor"),

            rx.image(
                src="/images/pixel-preview.png",
                alt="Pixel-art portrait of Dev Hajariwala",
                class_name="pixel-face",
            ),

            rx.box(
                *[
                    rx.box(class_name="pixel-spark")
                    for _ in range(12)
                ],
                class_name="pixel-sparks",
                aria_hidden=True,
            ),

            class_name="orb pixel-stage",
        ),

        class_name="hero-visual",
    )

# ==========================================
# SECTION HEADING
# ==========================================

def heading(kicker, title):

    return rx.box(

        rx.text(
            kicker,
            class_name="eyebrow",
        ),

        rx.heading(
            title,
            class_name="section-title",
        ),
    )


# ==========================================
# HERO SECTION
# ==========================================

def hero():

    return rx.box(

        rx.box(

            rx.text(
                "Hi, I am",
                class_name="eyebrow",
            ),

            rx.heading(

                "Dev",

                rx.text(
                    "Hajariwala",
                    as_="span",
                    class_name="gradient",
                ),

                class_name="hero-title",
            ),

            rx.text(
                "A Full Stack Web Developer",
                class_name="intro",
            ),

            rx.box(

                link(
                    "Resume",
                    "/resume.pdf",
                    "primary",
                    True,
                ),

                link(
                    "Hire me",
                    "#contact",
                    "pill",
                ),

                class_name="actions",
            ),

            class_name="hero-copy",
        ),

        orbital(),

        rx.link(
            rx.box(aria_hidden=True),
            href="#skills",
            aria_label="Scroll to tech stack",
            class_name="hero-scroll",
        ),

        class_name="hero",
    )


# ==========================================
# ANIMATED PROJECT VISUAL
# ==========================================

def visual(p, i):

    image_path = get_project_image(p)

    if image_path:

        artwork = rx.image(
            src=image_path,
            alt=f"{p[1]} project cover",
            class_name="project-image",
            loading="lazy",
        )

    else:

        # Fallback if image is not available

        artwork = rx.box(

            rx.box(
                class_name="art-grid",
            ),

            rx.box(
                class_name="art-orbit",
            ),

            rx.text(
                p[7],
                class_name="art-word",
            ),

            class_name="project-fallback",
        )

    return rx.box(

        artwork,

        # Gradient overlay
        rx.box(
            class_name="project-overlay",
        ),

        # Animated background grid
        rx.box(
            class_name="project-image-grid",
        ),

        # Cinematic shine effect
        rx.box(
            class_name="project-shine",
        ),

        # Project category
        rx.box(
            p[7],
            class_name="project-badge",
        ),

        # Project number
        rx.box(
            f"{i + 1:02d} / SYSTEM",
            class_name="project-number",
        ),

        # Floating arrow
        rx.box(
            "↗",
            class_name="project-arrow",
        ),

        class_name=f"art project-visual art{i % 4}",
    )


# ==========================================
# ANIMATED PROJECT CARD
# ==========================================

def card(p, i):

    project_url = "/work/" + p[0]
    return rx.dialog.root(
        rx.dialog.trigger(
            rx.el.button(
                visual(p, i),
                rx.box(
                    rx.text(p[1], as_="span", class_name="card-title"),
                    rx.text(p[2], as_="span", class_name="preview-category"),
                    class_name="card-body",
                ),
                type="button",
                class_name="project-card animated-project",
                style={"--card-delay": f"{i * 0.12}s"},
            ),
            as_child=True,
        ),
        rx.dialog.content(
            rx.box(
                rx.dialog.title(p[1]),
                rx.dialog.close(
                    rx.el.button("Close", type="button", class_name="pill menu-button"),
                    as_child=True,
                ),
                class_name="overlay-header",
            ),
            rx.dialog.description(p[3]),
            visual(p, i),
            rx.text(p[5], class_name="muted"),
            rx.box(
                *[rx.text(tech.strip(), class_name="chip") for tech in p[4].split(",")],
                class_name="chips",
            ),
            link("Full project details", project_url, "primary"),
            class_name="portfolio-overlay project-preview",
        ),
    )



# ==========================================
# PROJECTS SECTION
# ==========================================

def projects_section():

    return rx.box(

        rx.box(

            rx.heading("Projects", class_name="section-title"),

            class_name="section-head",
        ),

        rx.box(

            *[
                card(p, i)
                for i, p in enumerate(PROJECTS)
            ],

            class_name="project-grid",
        ),

        id="work",

        class_name="section portfolio-projects",
    )


# ==========================================
# STATISTICS
# ==========================================

def statistics():

    stats_data = [

        ("1+", "Years of experience"),

        ("4+", "Full-stack applications"),

        ("25%", "Query/system performance improvement"),

        ("8.49", "B.E. CGPA / 10"),
    ]

    return rx.box(

        *[
            rx.box(

                rx.heading(
                    value,
                    class_name="stat-number",
                ),

                rx.text(
                    label,
                    class_name="muted",
                ),

                class_name="stat",
            )

            for value, label in stats_data
        ],

        class_name="stats",
    )


# ==========================================
# EXPERIENCE SECTION
# ==========================================

def experience_section():

    return rx.box(

        *[
            rx.box(

                rx.text(
                    date,
                    class_name="eyebrow",
                ),

                rx.box(

                    rx.heading(
                        title,
                        size="5",
                    ),

                    rx.text(
                        company,
                        class_name="action",
                    ),

                    rx.text(
                        summary,
                        class_name="muted",
                    ),
                ),

                class_name="timeline",
            )

            for date, title, company, summary
            in EXPERIENCE
        ],
    )


# ==========================================
# SKILLS SECTION
# ==========================================

def skills_section():

    keys = [
        (category, skill)
        for category, skills in SKILLS.items()
        for skill in skills
    ]
    key_labels = {
        "Angular": "A", "React": "⚛", "TypeScript": "TS", "Next.js": "N",
        "Tailwind CSS": "TW", "C#": "C#", ".NET Core": "NET", "Python": "Py",
        "Spring Boot": "SB", "REST APIs": "API", "SQL Server": "SQL",
        "PostgreSQL": "Pg", "MongoDB": "MDB", "SQLite": "SL",
        "DynamoDB": "DDB", "AWS Lambda": "λ", "S3": "S3",
        "Docker": "DK", "Kafka": "K", "MCP": "MCP", "ChatGPT API": "AI",
    }
    return rx.box(
        rx.heading("Tech Stack", class_name="section-title"),
        rx.text("Press a key to explore", class_name="muted"),
        rx.tabs.root(
            rx.box(
                rx.box(
                    rx.text("Explore my skills", class_name="stack-skill"),
                    rx.text("Pick a key", class_name="muted"),
                    class_name="stack-placeholder",
                ),
                *[
                    rx.tabs.content(
                        rx.text(skill, class_name="stack-skill"),
                        rx.text(category, class_name="muted"),
                        value=skill,
                    )
                    for category, skill in keys
                ],
                aria_live="polite",
                class_name="stack-readout",
            ),
            rx.tabs.list(
                *[
                    rx.tabs.trigger(
                        key_labels.get(skill, skill),
                        value=skill,
                        title=skill,
                        aria_label=skill,
                        class_name=f"stack-key stack-key-{index % 6}",
                    )
                    for index, (_, skill) in enumerate(keys)
                ],
                class_name="stack-keys",
            ),
            default_value="",
            class_name="stack-browser",
        ),
        id="skills",
        class_name="section stack-section",
    )


# ==========================================
# EDUCATION SECTION
# ==========================================

def education_section():

    return rx.box(

        rx.heading(
            "Education",
            class_name="subhead",
        ),

        rx.box(

            rx.heading(
                "Bachelor of Engineering",
                size="5",
            ),

            rx.text(
                "Computer Engineering",
                class_name="action",
            ),

            rx.text(
                "LDRP Institute of Technology and Research",
                class_name="muted",
            ),

            rx.text(
                "August 2022 – April 2026",
                class_name="muted",
            ),

            rx.text(
                "CGPA: 8.49 / 10.0",
                class_name="eyebrow",
            ),

            class_name="skill",
        ),
    )


# ==========================================
# ABOUT SECTION
# ==========================================

def about_section():

    return rx.box(

        rx.heading("Experience", class_name="section-title"),

        rx.text(
            "Full-stack software engineer based in Gandhinagar, Gujarat.",
            class_name="about-summary muted",
        ),

        rx.box(experience_section(), education_section(), class_name="experience-content"),

        id="about",

        class_name="section portfolio-about",
    )


# ==========================================
# CONTACT SECTION
# ==========================================

def contact_section():

    return rx.box(
        rx.heading("Let's work together", class_name="section-title"),
        rx.box(
            rx.el.form(
                rx.heading("Contact Form", class_name="contact-form-title"),
                rx.text("Open your email app to send your message.", class_name="muted"),
                rx.el.label(
                    "Full name",
                    rx.el.input(name="Name", placeholder="Your name", auto_complete="name", required=True),
                ),
                rx.el.label(
                    "Email address",
                    rx.el.input(name="Email", type="email", placeholder="you@example.com", auto_complete="email", required=True),
                ),
                rx.el.label(
                    "Your message",
                    rx.el.textarea(name="Message", placeholder="How can I help?", required=True, rows="5"),
                    class_name="contact-message",
                ),
                rx.el.button("Open email draft", type="submit", class_name="primary"),
                action=f"mailto:{EMAIL}",
                method="post",
                enc_type="text/plain",
                class_name="contact-form",
            ),
            orbital(),
            class_name="contact-layout",
        ),
        id="contact",
        class_name="section portfolio-contact",
    )


# ==========================================
# FOOTER
# ==========================================

def footer():

    return rx.box(

        rx.text(
            "© 2026 Dev Hajariwala",
        ),

        rx.text(
            "Built with Python & Reflex",
        ),

        link(
            "Back to top ↑",
            "#top",
        ),

        class_name="footer",
    )


# ==========================================
# HOME PAGE
# ==========================================

def home():

    return rx.box(

        nav(),

        hero(),

        skills_section(),

        rx.box(
            rx.box(
                rx.box(
                    *[
                        rx.box(class_name=f"stack-key stack-key-{index % 6}")
                        for index in range(sum(map(len, SKILLS.values())))
                    ],
                    class_name="stack-keys",
                ),
                class_name="stack-browser background-board",
                aria_hidden=True,
            ),
            about_section(),
            projects_section(),
            contact_section(),
            class_name="portfolio-scenes",
        ),

        footer(),

        id="top",

        class_name="site portfolio-home",
    )


# ==========================================
# PROJECT DETAIL PAGE
# ==========================================

def detail(p, i):

    def page():

        next_project = PROJECTS[
            (i + 1) % len(PROJECTS)
        ]

        return rx.box(

            nav(),

            rx.box(

                link(
                    "← All projects",
                    "/#work",
                ),

                rx.text(
                    p[2],
                    class_name="eyebrow",
                ),

                rx.heading(
                    p[1],
                    class_name="detail-title",
                ),

                rx.text(
                    p[3],
                    class_name="intro",
                ),

                # Project cover image
                visual(p, i),

                rx.heading(
                    "Overview & contributions",
                    class_name="subhead",
                ),

                rx.text(
                    p[5],
                    class_name="intro",
                ),

                rx.heading(
                    "Technology",
                    class_name="subhead",
                ),

                rx.box(

                    *[
                        rx.text(
                            technology.strip(),
                            class_name="chip",
                        )

                        for technology in p[4].split(",")
                    ],

                    class_name="chips",
                ),

                (
                    link(
                        "Visit official project ↗"
                        if i < 2
                        else "View repository ↗",

                        p[6],

                        "primary",

                        True,
                    )

                    if p[6]

                    else rx.text(
                        "No public project link supplied.",
                        class_name="muted",
                    )
                ),

                rx.text(
                    "Project cover artwork may be illustrative.",
                    class_name="muted",
                ),

                rx.box(

                    rx.text(
                        "NEXT PROJECT",
                        class_name="eyebrow",
                    ),

                    link(
                        next_project[1] + " ↗",

                        "/work/" + next_project[0],

                        "next-link",
                    ),

                    class_name="next",
                ),

                class_name="section detail",
            ),

            footer(),

            id="top",

            class_name="site",
        )

    return page


# ==========================================
# REFLEX APP CONFIGURATION
# ==========================================

app = rx.App(
    stylesheets=[
        "/style.css",
        "/projects.css",
        "/pixels.css",
        "/studio.css",
    ],
    theme=rx.theme(
        appearance="dark",
        accent_color="violet",
    ),
)


# ==========================================
# HOME PAGE ROUTE
# ==========================================

app.add_page(

    home,

    route="/",

    title="Dev Hajariwala | Software Engineer",

    description=(
        "Dev Hajariwala — Full Stack Developer "
        "and Software Engineer based in India."
    ),
)


# ==========================================
# PROJECT DETAIL ROUTES
# ==========================================

for i, p in enumerate(PROJECTS):

    app.add_page(

        detail(p, i),

        route="/work/" + p[0],

        title=p[1] + " | Dev Hajariwala",

        description=p[3],
    )
