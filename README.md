# Portfolio

Personal portfolio site, served by GitHub Pages. Plain HTML and CSS, no build step.

- `index.html` — home: intro, map of my work, projects by topic
- `timeline.html` — the same work as a chronological journey
- `style.css` — all styling
- `images/` — project figures
- `files/` — downloadable documents (CV, thesis, reports)

## Preview locally

Open `index.html` in a browser.

## Add a figure to a project

Put the image in `images/`, then inside the project's `<article class="feature">` (or `<div class="card">`) add:

```html
<figure><img src="images/my-figure.png" alt="Short description"></figure>
```

## Publish

In the repository settings on GitHub, under Pages, choose "Deploy from a branch", branch `main`, folder `/ (root)`.
The repository is named `rafipoor.github.io`, so the site is served at https://rafipoor.github.io/.
