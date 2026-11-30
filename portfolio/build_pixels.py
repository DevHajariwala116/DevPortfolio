
from PIL import Image, ImageDraw, ImageOps # type: ignore
from pathlib import Path
import random
import sys


ROOT = Path(__file__).resolve().parents[1]

N = 36

BACKGROUND = "#080912"

AVATAR_CSS = """
.orb.pixel-stage {
    position: relative;
    display: grid;
    place-items: center;
    width: min(100%, 460px);
    aspect-ratio: 1;
    perspective: 1100px;
    isolation: isolate;
}

.avatar-halo {
    position: absolute;
    inset: 9%;
    border: 1px solid rgba(109, 248, 245, 0.16);
    border-radius: 50%;
    background: radial-gradient(circle, rgba(109, 248, 245, 0.08), transparent 68%);
    box-shadow: 0 0 90px rgba(109, 248, 245, 0.08), inset 0 0 70px rgba(170, 131, 255, 0.08);
    animation: avatar-halo-pulse 6s ease-in-out infinite;
}

.avatar-halo::before,
.avatar-halo::after {
    position: absolute;
    content: "";
    inset: 9%;
    border: 1px solid rgba(170, 131, 255, 0.18);
    border-radius: 50%;
    transform: rotateX(68deg) rotateZ(-18deg);
}

.avatar-halo::after {
    inset: 17%;
    border-color: rgba(109, 248, 245, 0.14);
    transform: rotateX(68deg) rotateZ(28deg);
}

.avatar-floor {
    position: absolute;
    bottom: 13%;
    width: 66%;
    height: 12%;
    border-radius: 50%;
    background: radial-gradient(ellipse, rgba(109, 248, 245, 0.24), rgba(170, 131, 255, 0.12) 42%, transparent 72%);
    filter: blur(12px);
    transform: rotateX(72deg);
}

.pixel-face {
    position: relative;
    width: min(360px, 84vw);
    aspect-ratio: 1;
    transform-style: preserve-3d;
    transform: rotateX(5deg) rotateY(-10deg);
    animation: avatar-float 6s ease-in-out infinite;
    transition: transform 450ms ease;
}

.pixel {
    position: absolute;
    top: var(--y);
    left: var(--x);
    width: calc(100% / 36);
    height: calc(100% / 36);
    background: var(--c);
    box-shadow: inset 0 0 0 0.4px rgba(255, 255, 255, 0.12), 0 0 7px rgba(109, 248, 245, 0.12), 0 0 12px rgba(170, 131, 255, 0.1);
    opacity: 1;
    transform: translate3d(0, 0, 0);
    transition: transform 850ms cubic-bezier(0.2, 0.75, 0.25, 1), opacity 500ms ease;
    will-change: transform, opacity;
}

.pixel-stage:hover .pixel-face {
    animation-play-state: paused;
    transform: rotateX(0) rotateY(0) scale(1.035);
}

.pixel-stage:hover .pixel-face .pixel {
    opacity: 0.3;
    transform: translate3d(var(--dx), var(--dy), var(--dz)) rotate(12deg) scale(0.72);
    transition-delay: var(--delay);
}

.avatar-tag,
.avatar-hint {
    position: absolute;
    z-index: 1;
    color: var(--text, #f5f6ff);
    font: 600 10px/1.5 monospace;
    letter-spacing: 1.4px;
    text-align: center;
}

.avatar-tag {
    top: 7%;
    color: #6df8f5;
}

.avatar-hint {
    bottom: 7%;
    color: rgba(245, 246, 255, 0.62);
    transition: color 250ms ease;
}

.pixel-stage:hover .avatar-hint {
    color: #6df8f5;
}

@keyframes avatar-float {
    0%, 100% { translate: 0 0; }
    50% { translate: 0 -9px; }
}

@keyframes avatar-halo-pulse {
    0%, 100% { opacity: 0.68; }
    50% { opacity: 1; }
}

@media (max-width: 600px) {
    .orb.pixel-stage {
        max-width: 350px;
    }

    .pixel-face {
        width: min(300px, 82vw);
    }
}

@media (prefers-reduced-motion: reduce) {
    .avatar-halo,
    .pixel-face {
        animation: none;
    }

    .pixel,
    .avatar-hint {
        transition: none;
    }
}
"""


# =====================================
# CREATE FUTURISTIC DEVELOPER AVATAR
# =====================================

def create_avatar():

    image = Image.new(
        "RGB",
        (360, 360),
        BACKGROUND
    )

    draw = ImageDraw.Draw(image)

    # Body

    draw.polygon(
        [
            (24, 350),
            (49, 287),
            (112, 258),
            (139, 237),
            (221, 237),
            (248, 258),
            (311, 287),
            (336, 350)
        ],
        fill="#25204e"
    )

    # Jacket

    draw.polygon(
        [
            (70, 350),
            (108, 270),
            (151, 300),
            (180, 350),
            (209, 300),
            (252, 270),
            (290, 350)
        ],
        fill="#403378"
    )

    # Neck

    draw.rectangle(
        (151, 212, 209, 273),
        fill="#7165ad"
    )

    # Face

    draw.polygon(
        [
            (111, 100),
            (142, 66),
            (219, 66),
            (251, 101),
            (246, 195),
            (220, 235),
            (180, 249),
            (140, 235),
            (114, 195)
        ],
        fill="#9b8ed0"
    )

    # Face shadow

    draw.polygon(
        [
            (180, 76),
            (219, 66),
            (251, 101),
            (246, 195),
            (220, 235),
            (180, 249)
        ],
        fill="#6255a3"
    )

    # Hair

    draw.polygon(
        [
            (102, 140),
            (98, 93),
            (126, 56),
            (178, 40),
            (232, 53),
            (263, 92),
            (251, 145),
            (229, 108),
            (174, 92),
            (131, 120)
        ],
        fill="#292345"
    )

    # Hair highlights

    draw.polygon(
        [
            (103, 91),
            (130, 57),
            (178, 40),
            (232, 53),
            (210, 69),
            (153, 73),
            (127, 106)
        ],
        fill="#514387"
    )

    # Futuristic VR glasses

    draw.rounded_rectangle(
        (105, 132, 255, 177),
        radius=10,
        fill="#17182f",
        outline="#6df8f5",
        width=5
    )

    # Left eye

    draw.rectangle(
        (123, 148, 165, 157),
        fill="#6df8f5"
    )

    # Right eye

    draw.rectangle(
        (195, 148, 237, 157),
        fill="#aa83ff"
    )

    # Nose

    draw.polygon(
        [
            (180, 170),
            (169, 199),
            (190, 199)
        ],
        fill="#b8a8ed"
    )

    # Mouth

    draw.line(
        (159, 215, 201, 215),
        fill="#42356e",
        width=5
    )

    # Neon jacket highlights

    draw.line(
        (112, 270, 151, 300, 180, 350),
        fill="#6df8f5",
        width=5
    )

    draw.line(
        (248, 270, 209, 300, 180, 350),
        fill="#aa83ff",
        width=5
    )

    return image.resize(
        (N, N),
        Image.Resampling.LANCZOS
    )


# =====================================
# LOAD CUSTOM PHOTO OR DEFAULT AVATAR
# =====================================

if len(sys.argv) > 1:

    image = ImageOps.fit(
        Image.open(sys.argv[1]).convert("RGB"),
        (N, N)
    )

else:

    image = create_avatar()


# =====================================
# CONVERT IMAGE TO CSS PIXELS
# =====================================

rng = random.Random(42)

css = []

pixel_count = 0

for y in range(N):

    for x in range(N):

        color = image.getpixel((x, y))

        # Ignore dark background pixels

        difference = max(
            abs(color[i] - [8, 9, 18][i])
            for i in range(3)
        )

        if difference < 18:
            continue

        hex_color = "#%02x%02x%02x" % color

        dx = rng.randint(-190, 190)
        dy = rng.randint(-190, 190)
        dz = rng.randint(-180, 180)

        delay = rng.random() * 1.3

        css.append(
            f".px{pixel_count} {{"
            f"--x: {x / N * 100:.4f}%;"
            f"--y: {y / N * 100:.4f}%;"
            f"--c: {hex_color};"
            f"--dx: {dx}px;"
            f"--dy: {dy}px;"
            f"--dz: {dz}px;"
            f"--delay: {delay:.2f}s;"
            f"}}"
        )

        pixel_count += 1


# =====================================
# GENERATE PROJECT FILES
# =====================================

assets_folder = ROOT / "assets"
portfolio_folder = ROOT / "portfolio"

assets_folder.mkdir(exist_ok=True)
portfolio_folder.mkdir(exist_ok=True)

(assets_folder / "pixels.css").write_text(
    AVATAR_CSS.strip() + "\n\n" + "\n".join(css),
    encoding="utf-8"
)

(portfolio_folder / "pixel_data.py").write_text(
    f"PIXEL_COUNT = {pixel_count}\n",
    encoding="utf-8"
)

print("--------------------------------")
print("3D Pixel Avatar Generated")
print(f"Total Pixels: {pixel_count}")
print("assets/pixels.css created")
print("portfolio/pixel_data.py created")
print("--------------------------------")
