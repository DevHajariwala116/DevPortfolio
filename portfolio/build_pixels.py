
from PIL import Image, ImageOps, ImageEnhance
from pathlib import Path
from collections import deque
import sys


ROOT = Path(__file__).resolve().parents[1]

# Pixel resolution
N = 128

DEFAULT_IMAGE = ROOT / "assets" / "images" / "profile.png"


# =====================================
# AVATAR CSS
# =====================================

AVATAR_CSS = """
.site .hero-visual {
    position: relative;
    display: flex;
    align-items: center;
    justify-content: center;
    width: 100%;
    min-width: 0;
    min-height: 480px;
    perspective: 1400px;
    overflow: visible;
    isolation: isolate;
}

.site .hero-visual .pixel-stage {
    position: relative !important;
    display: block !important;
    width: 100% !important;
    max-width: 560px;
    height: auto !important;
    aspect-ratio: 1;
    margin: auto;
    perspective: 1400px;
    overflow: visible !important;
    isolation: isolate;
}

/* AVATAR HALO */

.avatar-halo {
    position: absolute;
    inset: 8%;
    border: 1px solid rgba(109, 248, 245, 0.20);
    border-radius: 50%;
    background: radial-gradient(
        circle,
        rgba(109, 248, 245, 0.10),
        transparent 70%
    );
    box-shadow:
        0 0 90px rgba(109, 248, 245, 0.10),
        inset 0 0 70px rgba(170, 131, 255, 0.10);

    animation: profile-halo-pulse 6s ease-in-out infinite;
}

.avatar-halo::before,
.avatar-halo::after {
    position: absolute;
    content: "";
    inset: 10%;
    border: 1px solid rgba(170, 131, 255, 0.25);
    border-radius: 50%;
    transform: rotateX(65deg) rotateZ(-20deg);
}

.avatar-halo::after {
    inset: 18%;
    border-color: rgba(109, 248, 245, 0.20);
    transform: rotateX(65deg) rotateZ(30deg);
}

/* AVATAR FLOOR */

.avatar-floor {
    position: absolute;
    bottom: 10%;
    left: 17%;
    width: 66%;
    height: 12%;
    border-radius: 50%;
    background: radial-gradient(
        ellipse,
        rgba(109, 248, 245, 0.25),
        rgba(170, 131, 255, 0.15) 42%,
        transparent 72%
    );
    filter: blur(12px);
    transform: rotateX(72deg);
}

/* PIXEL FACE */

.site .hero-visual .pixel-face {
    position: absolute !important;
    display: block !important;

    width: 80% !important;
    height: auto !important;
    aspect-ratio: 1;

    top: 50% !important;
    left: 50% !important;

    opacity: 1 !important;
    visibility: visible !important;

    transform-style: preserve-3d;
    transform-origin: center;

    transform: translate(-50%, -50%) !important;

    animation: profile-float 7s ease-in-out infinite !important;

    image-rendering: pixelated;
    object-fit: contain;
    overflow: visible !important;
    z-index: 5;
}

/* AVATAR LABELS */

.avatar-tag,
.avatar-hint {
    position: absolute;
    left: 50%;
    transform: translateX(-50%);
    z-index: 10;

    font: 600 10px/1.5 monospace;
    letter-spacing: 1.5px;
    text-align: center;
    white-space: nowrap;
}

.avatar-tag {
    top: 4%;
    color: #6df8f5;
}

.avatar-hint {
    bottom: 4%;
    color: rgba(245, 246, 255, 0.65);
}

/* THEME-MATCHING PIXEL SHIMMER */

.pixel-sparks {
    position: absolute;
    inset: 10%;
    z-index: 6;
    pointer-events: none;
}

.pixel-spark {
    position: absolute;
    width: 3px;
    height: 3px;
    background: var(--spark-color);
    opacity: 0;
    animation: pixel-twinkle 4.8s steps(1, end) infinite;
    animation-delay: var(--spark-delay);
}

.pixel-spark:nth-child(1) { left: 18%; top: 19%; --spark-color: var(--cyan); --spark-delay: 0.2s; }
.pixel-spark:nth-child(2) { left: 76%; top: 22%; --spark-color: var(--purple); --spark-delay: 1.4s; }
.pixel-spark:nth-child(3) { left: 12%; top: 39%; --spark-color: var(--purple); --spark-delay: 2.1s; }
.pixel-spark:nth-child(4) { left: 86%; top: 42%; --spark-color: var(--cyan); --spark-delay: 0.8s; }
.pixel-spark:nth-child(5) { left: 22%; top: 58%; --spark-color: var(--cyan); --spark-delay: 3.2s; }
.pixel-spark:nth-child(6) { left: 81%; top: 62%; --spark-color: var(--purple); --spark-delay: 2.6s; }
.pixel-spark:nth-child(7) { left: 34%; top: 76%; --spark-color: var(--purple); --spark-delay: 0.5s; }
.pixel-spark:nth-child(8) { left: 67%; top: 79%; --spark-color: var(--cyan); --spark-delay: 3.8s; }
.pixel-spark:nth-child(9) { left: 10%; top: 69%; --spark-color: var(--cyan); --spark-delay: 1.9s; }
.pixel-spark:nth-child(10) { left: 91%; top: 31%; --spark-color: var(--purple); --spark-delay: 3.1s; }
.pixel-spark:nth-child(11) { left: 42%; top: 13%; --spark-color: var(--purple); --spark-delay: 2.8s; }
.pixel-spark:nth-child(12) { left: 58%; top: 88%; --spark-color: var(--cyan); --spark-delay: 1.1s; }

.pixel-stage:hover .avatar-hint {
    color: #6df8f5;
}

/* FLOATING ANIMATION */

@keyframes profile-float {
    0%, 100% {
        translate: 0 0;
        rotate: y -8deg;
    }

    50% {
        translate: 0 -16px;
        rotate: y 8deg;
    }
}

/* HALO ANIMATION */

@keyframes profile-halo-pulse {
    0%, 100% {
        opacity: 0.65;
    }

    50% {
        opacity: 1;
    }
}

@keyframes pixel-twinkle {
    0%, 69%, 100% {
        opacity: 0;
        transform: scale(0.7);
    }

    74%, 84% {
        opacity: 0.85;
        transform: scale(1.15);
        box-shadow: 0 0 6px var(--spark-color);
    }
}

/* MOBILE RESPONSIVE */

@media (max-width: 768px) {

    .site .hero-visual {
        min-height: 350px;
    }

    .site .hero-visual .pixel-stage {
        max-width: 380px;
    }

    .site .hero-visual .pixel-face {
        width: 80% !important;
    }
}

@media (max-width: 480px) {

    .site .hero-visual {
        min-height: 300px;
    }

    .site .hero-visual .pixel-stage {
        max-width: 320px;
    }
}

/* ACCESSIBILITY */

@media (prefers-reduced-motion: reduce) {

    .site .hero-visual .pixel-face,
    .avatar-halo {
        animation: none !important;
    }

    .pixel-spark {
        animation: none !important;
        opacity: 0;
    }
}
"""


# =====================================
# LOAD PROFILE IMAGE
# =====================================

def remove_warm_background(image):
    width, height = image.size
    pixels = image.load()
    visited = bytearray(width * height)
    queue = deque()

    def is_background(x, y):
        red, green, blue, _ = pixels[x, y]
        return (
            28 <= red <= 165
            and red - green >= 12
            and red > green * 1.22
            and green > blue * 1.12
            and blue <= 85
        )

    for x in range(width):
        for y in (0, height - 1):
            index = y * width + x
            if is_background(x, y) and not visited[index]:
                visited[index] = 1
                queue.append((x, y))

    for y in range(height):
        for x in (0, width - 1):
            index = y * width + x
            if is_background(x, y) and not visited[index]:
                visited[index] = 1
                queue.append((x, y))

    while queue:
        x, y = queue.popleft()
        for next_x, next_y in (
            (x - 1, y),
            (x + 1, y),
            (x, y - 1),
            (x, y + 1),
        ):
            if not (0 <= next_x < width and 0 <= next_y < height):
                continue
            index = next_y * width + next_x
            if not visited[index] and is_background(next_x, next_y):
                visited[index] = 1
                queue.append((next_x, next_y))

    for y in range(height):
        for x in range(width):
            if visited[y * width + x]:
                red, green, blue, _ = pixels[x, y]
                pixels[x, y] = (red, green, blue, 0)

    return image


def load_image(image_path):

    if not image_path.exists():
        raise FileNotFoundError(
            f"Profile image not found: {image_path}"
        )

    image = Image.open(image_path)

    image = ImageOps.exif_transpose(image)

    image = image.convert("RGBA")

    # Preserve transparent background
    alpha = image.getchannel("A")

    # Crop unnecessary transparent space
    bbox = alpha.getbbox()

    if bbox:
        image = image.crop(bbox)

    # Improve photo colors slightly
    image = ImageEnhance.Contrast(image).enhance(1.08)

    image = ImageEnhance.Color(image).enhance(1.05)

    # Crop the portrait around the face and shoulders without stretching.
    image = ImageOps.fit(
        image,
        (N - 4, N - 4),
        method=Image.Resampling.LANCZOS,
        centering=(0.5, 0),
    )

    image = remove_warm_background(image)

    # Transparent pixel canvas
    canvas = Image.new(
        "RGBA",
        (N, N),
        (0, 0, 0, 0)
    )

    offset_x = (N - image.width) // 2
    offset_y = (N - image.height) // 2

    canvas.paste(
        image,
        (offset_x, offset_y)
    )

    return canvas


# =====================================
# SELECT IMAGE
# =====================================

if len(sys.argv) > 1:
    image_path = Path(sys.argv[1])
else:
    image_path = DEFAULT_IMAGE

image = load_image(image_path)


# =====================================
# GENERATE PIXEL PREVIEW
# =====================================

# =====================================
# GENERATE PROJECT FILES
# =====================================

assets_folder = ROOT / "assets"

portfolio_folder = ROOT / "portfolio"

images_folder = assets_folder / "images"

assets_folder.mkdir(parents=True, exist_ok=True)

portfolio_folder.mkdir(parents=True, exist_ok=True)

images_folder.mkdir(parents=True, exist_ok=True)


# Generate pixels.css

(assets_folder / "pixels.css").write_text(
    AVATAR_CSS.strip() + "\n",
    encoding="utf-8"
)


# Generate pixel preview image

preview = image.resize(
    (480, 480),
    Image.Resampling.NEAREST
)

preview.save(
    images_folder / "pixel-preview.png"
)


# =====================================
# SUCCESS MESSAGE
# =====================================

print("=" * 45)
print("CUSTOM 3D PIXEL AVATAR GENERATED")
print("=" * 45)

print(f"Source Image : {image_path}")
print(f"Pixel Grid   : {N} x {N}")

print("\nGenerated Files:")

print("1. assets/pixels.css")
print("2. assets/images/pixel-preview.png")

print("\nGeneration Completed Successfully!")
print("=" * 45)
