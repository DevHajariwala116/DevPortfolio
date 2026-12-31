# Dev Portfolio

The Reflex app serves a home page and one detail page per entry in PROJECTS.
The browser runs the canvas portrait effect, scroll animations and skill transitions locally.

## Run on Windows

From the project root, create a virtual environment if needed and install dependencies.

```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\reflex.exe run
```

Open [localhost:3000](http://localhost:3000). Development mode uses port 8000 for the backend.
For a production preview, stop the development server and run the following command.

```powershell
.\.venv\Scripts\reflex.exe run --env prod --single-port --frontend-port 3000 --backend-port 3000
```

Restart the production preview after editing files.

## Customize

- `portfolio/data.py` holds the summary, skills, experience, projects and contact links.
- `portfolio/portfolio.py` defines the pages, education, languages, certifications and skill icons.
- `assets/images/covers/<slug>.svg` supplies the animated cover for each project.
- `assets/images/profile.png` and `assets/resume.pdf` are the portrait and downloadable résumé.
- `assets/motion.js` handles the portrait, stacked cards and skills. The stylesheets are registered in `portfolio/portfolio.py`.

## Check the build

```powershell
.\.venv\Scripts\reflex.exe compile --dry
```
