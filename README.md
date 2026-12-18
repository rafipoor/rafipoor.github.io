# Portfolio

Personal portfolio site, served by GitHub Pages. Plain HTML and CSS, no build step.

- `index.html` — all content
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
A repository named `Portfolio` is served at `https://rafipoor.github.io/Portfolio/`; one named `rafipoor.github.io` at `https://rafipoor.github.io/`.
