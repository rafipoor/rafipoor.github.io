# Portfolio: context for Claude Code

Personal portfolio site for job applications, hosted on GitHub Pages from `rafipoor/rafipoor.github.io`
→ https://rafipoor.github.io/ (repo renamed from `Portfolio` in Dec 2026; local folder is still `Portfolio/`)

## Style rules (from the owner)
- Professional and simple. No animations, effects or JavaScript frameworks.
- Informative and easy to scan; show the full range of work **since undergrad**, not only recent work.
- Plain HTML + CSS only (`index.html`, `style.css`), no build step. Must work on phones and print cleanly.

## Content rules
- All content comes from the owner's CV or from material the owner provides.
- **Never invent** dates, institutions, tools, results or claims. If something is missing, ask.
- No home address or phone number on the site.
- Figures go in `images/`, documents (CV PDF, thesis, reports) in `files/`. Each research entry has a commented-out `<figure>` slot.

## GitHub account setup (decided Dec 2026)
- `rafipoor` (personal, since 2013) is the main account: portfolio and all personal projects.
- `hossein-rafipoor` is a work account, kept as a dormant backup.
- Personal projects are developed on the owner's personal laptop, not the work laptop.
- Remote: `git@github.com:rafipoor/rafipoor.github.io.git` (SSH). The personal laptop uses `~/.ssh/id_ed25519_github`
  (added to `rafipoor`; `~/.ssh/config` routes github.com to it).
- Independence from Oxford: `rafipoor` uses a personal primary email; **no Oxford email on this account**
  (Copilot/Education benefits not needed). Commits use the noreply address
  `4143679+rafipoor@users.noreply.github.com`, set per repo (`git config user.email`), since the global
  git email on this laptop is the Oxford one.

## Status
Done:
- First version of the site built from the CV (intro, research, 18 projects grouped by area, experience,
  education, publications, teaching, awards, leadership).
- SSH key set up on the personal laptop; pushed to GitHub (Dec 2026); repo renamed to `rafipoor.github.io`.

To do:
1. Owner to turn on Pages (Settings → Pages → Deploy from a branch → `main` / root), then check the live site.
2. Owner to review: descriptions of the two first-author papers; DOI links (built from CV, not checked).
3. Owner to supply: years/places for undated projects, programming languages and skills, Google Scholar link,
   FSL tool names and links (likely on git.fmrib.ox.ac.uk / FSL website), DIVE link, figures, thesis, reports.
4. Read the owner's old repos on `rafipoor` and link them from matching projects:
   `CNN` (likely the B.Sc. LeNet-5 thesis), `MachineLearningClass` (teaching), `DimensionalityReduction`,
   `FoldingPatterns`, `RSA_LanguageProject`.
5. Optional: GitHub profile README and bio for `rafipoor`; pin best 6 repos.
6. Account migration (owner does in browser): transfer own repos from `hossein-rafipoor` to `rafipoor`,
   park the old account. Do not move the Oxford email.
7. When starting any new personal repo on this laptop: set `user.email` to the noreply address first.
