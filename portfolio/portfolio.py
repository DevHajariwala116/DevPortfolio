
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
            link("Work", "/#work"),
            link("About", "/#about"),
            link("Contact", "/#contact"),
            class_name="navlinks",
        ),

        link(
            "GitHub ↗",
            GITHUB,
            "pill",
            True,
        ),

        class_name="nav",
    )


# ==========================================
# 3D PIXEL AVATAR
# ==========================================

def orbital():
    return rx.box(
        rx.box(
            rx.box(class_name="avatar-halo"),

            rx.box(class_name="avatar-floor"),

            rx.image(
                src="/images/pixel-preview.png",
                alt="Pixel-art portrait",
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

            rx.box(
                "Dev Hajariwala / DIGITAL AVATAR",
                class_name="avatar-tag",
            ),

            rx.box(
                "PIXEL ART / AMBIENT SHIMMER",
                class_name="avatar-hint",
            ),

            class_name="orb pixel-stage",
            aria_hidden=True,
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
                "◉ SOFTWARE ENGINEER / INDIA",
                class_name="eyebrow",
            ),

            rx.heading(

                "Engineering",

                rx.text(
                    "the future.",
                    as_="span",
                    class_name="gradient",
                ),

                class_name="hero-title",
            ),

            rx.text(
                "Dev Hajariwala — Full Stack Developer "
                "building reliable integrations, intelligent "
                "applications and seamless digital experiences.",
                class_name="intro",
            ),

            rx.box(

                link(
                    "Explore work ↓",
                    "#work",
                    "primary",
                ),

                link(
                    "Resume ↗",
                    "/resume.pdf",
                    "pill",
                    True,
                ),

                class_name="actions",
            ),

            class_name="hero-copy",
        ),

        orbital(),

        rx.text(
            f"01 — {len(PROJECTS):02d} / SELECTED SYSTEMS",
            class_name="hero-index",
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

    return rx.link(

        visual(p, i),

        rx.box(

            rx.text(
                p[2],
                class_name="eyebrow",
            ),

            rx.heading(
                p[1],
                class_name="card-title",
            ),

            rx.text(
                p[3],
                class_name="muted",
            ),

            rx.box(

                rx.text(
                    "Explore project",
                ),

                rx.text(
                    "↗",
                    class_name="action-arrow",
                ),

                class_name="action project-action",
            ),

            class_name="card-body",
        ),

        href="/work/" + p[0],

        class_name="project-card animated-project",

        style={
            "--card-delay": f"{i * 0.12}s",
        },
    )


# ==========================================
# PROJECTS SECTION
# ==========================================

def projects_section():

    return rx.box(

        rx.box(

            heading(
                "01 / PORTFOLIO",
                "Selected work.",
            ),

            rx.text(
                "Professional systems and personal experiments.",
                class_name="muted",
            ),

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

        class_name="section",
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

        rx.heading(
            "Experience",
            class_name="subhead",
        ),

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

    return rx.box(

        rx.heading(
            "Technical toolkit",
            class_name="subhead",
        ),

        rx.box(

            *[
                rx.box(

                    rx.heading(
                        category,
                        size="4",
                    ),

                    rx.box(

                        *[
                            rx.text(
                                skill,
                                class_name="chip",
                            )

                            for skill in skills
                        ],

                        class_name="chips",
                    ),

                    class_name="skill",
                )

                for category, skills in SKILLS.items()
            ],

            class_name="skills",
        ),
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

        heading(
            "02 / PROFILE",
            "Beyond the code.",
        ),

        rx.text(
            "Software engineer with 1+ years of experience "
            "in full-stack applications, REST APIs and "
            "cloud services. Based in Gandhinagar, Gujarat.",
            class_name="intro",
        ),

        statistics(),

        experience_section(),

        skills_section(),

        education_section(),

        id="about",

        class_name="section",
    )


# ==========================================
# CONTACT SECTION
# ==========================================

def contact_section():

    return rx.box(

        heading(
            "03 / CONTACT",
            "Let's build something.",
        ),

        rx.text(
            "Open to conversations about software engineering, "
            "full-stack development and innovative digital solutions.",
            class_name="intro",
        ),

        rx.box(

            link(
                "Email me ↗",
                "mailto:" + EMAIL,
                "primary",
            ),

            link(
                "GitHub ↗",
                GITHUB,
                "pill",
                True,
            ),

            link(
                "View resume ↗",
                "/resume.pdf",
                "pill",
                True,
            ),

            class_name="actions",
        ),

        id="contact",

        class_name="section contact",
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

        projects_section(),

        about_section(),

        contact_section(),

        footer(),

        id="top",

        class_name="site",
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
