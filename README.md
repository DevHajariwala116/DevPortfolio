# Dev Portfolio — Futuristic 3D
Python Reflex application. No hand-written JavaScript, database, API token or external image service is needed. Reflex generates browser JavaScript internally. CSS perspective, orbit rings and gradients create the 3D-style visuals; this is not a WebGL/Three.js scene.

## Windows (Python 3.11 or 3.12)
Open PowerShell in this directory:
```
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
reflex run
```
If activation is blocked, use `.venv\Scripts\python.exe -m pip install -r requirements.txt` and `.venv\Scripts\reflex.exe run` instead. First run requires internet to install frontend dependencies. Open http://localhost:3000. Backend default is port 8000.

macOS/Linux: `python3 -m venv .venv`, `source .venv/bin/activate`, then same pip and reflex commands.

## Customize
- `portfolio/data.py`: projects, links, experience, and skills. GitHub links are a verified snapshot, not a live API feed.
- `portfolio/portfolio.py`: landing page and 8 project routes.
- `portfolio/build_pixels.py`: generate a face-focused 64×64 pixel avatar from `assets/images/profile.png` by default; run `python portfolio/build_pixels.py [path-to-image]`. It updates `assets/pixels.css`, `portfolio/pixel_data.py`, and `assets/images/pixel-preview.png`.
- `assets/style.css`: palette, CSS 3D, hover and scroll animations. Scroll reveal depends on browser support; otherwise content stays visible.
- `assets/resume.pdf`: original supplied resume, including personal contact details. Review/redact before publishing publicly. No LinkedIn URL was supplied, so none is invented.

Company projects link to public InfoElegant case studies; personal descriptions follow the supplied resume and checked repository names. Concept artwork is CSS, not screenshots. The reference Firma site was inaccessible, so this is an original design rather than a reproduction.

## Validation
Python source syntax and Reflex compilation pass. The browser preview confirms the generated face-focused avatar renders and disperses on hover.
