# Portfolio: context for Claude Code

Personal portfolio site for job applications, hosted on GitHub Pages from `rafipoor/rafipoor.github.io`
→ https://rafipoor.github.io/ (repo renamed from `Portfolio` in Dec 2026; local folder is still `Portfolio/`)

## Style rules (from the owner)
- Professional and simple. No animations, effects or JavaScript frameworks.
- Informative and easy to scan; show the full range of work **since undergrad**, not only recent work.
- Plain HTML + CSS only (`index.html`, `topics.html`, `map.html`, `style.css`), no build step. Must work on phones and print cleanly.
- The owner prefers the version-0 visual style (cards, full descriptions), not a stripped-down list.
- Three views with a "View by: Timeline | Topic | Map" switch (map.html is the third): `index.html` (Journey, chronological, newest first)
  and `topics.html` (work grouped by area). They share the intro, publications, teaching, awards and
  leadership: **edit shared sections in both files**. FSL tool cards appear in both: on the timeline inside
  their period (BENCH under DPhil; PSF, WHIM, TBSS pipe, DIVE under postdoc), on the topic page in the
  "Software in FSL" part of the Neuroimaging topic. Keep the card text identical in both.
- Timeline (newest first, owner agreed): each period holds Software in FSL → Research → Publications → Projects → Teaching → Leadership & outreach → Awards (no separate sections below the timeline except Contact).
  Every project has an owner-confirmed period (Dec 2026).
- Topic page categories (owner's choice): Neuroimaging (FSL tools first, then other imaging work),
  Machine learning, Computational neuroscience, Hardware engineering. A project may appear in several.
- Map page (`map.html`): a "map of my work" (static inline SVG, no JS); dots link to cards on topics.html: x = implementation, y = theory,
  one Gaussian-cluster ellipse per category (mean + covariance of its dots, owner wanted "Bayesian clustering" ovals,
  not traced boundaries); overlap projects sit where ellipses overlap. The script reports dots outside their own ellipse and places labels automatically to avoid collisions. Positions are the owner's judgement.
  Edit positions in `tools/work_map.py` and run `python3 tools/work_map.py`; it rewrites the block between
  the WORK-MAP markers in map.html. Category colours were checked for colour-blind separation
  (all pairs): neuroimaging #5a47a8 (methods development = solid outline, applications = dashed; the map splits
  neuroimaging in two, the topic page does not), ML #257de0, comp. neuro #00b894, hardware #f47230; region names are also
  written on the map and each outline has its own dash style, so colour is never the only cue.
- FSL tools are the flagship: BENCH, WHIM, TBSS pipe (author), DIVE (contributor), PSF (author, not merged).
  Tool years come from GitLab commit history (git.fmrib.ox.ac.uk/hossein).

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
- SSH key set up on the personal laptop; pushed to GitHub (Dec 2026); repo renamed to `rafipoor.github.io`; Pages live.
- Version 1 live (21 Dec 2026): timeline + topic views, FSL tools, 2026 awards, all projects dated by period.

To do:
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

## Next phase (from 22 Dec 2026)
Make each project rich: the owner goes through projects one by one and supplies figures and content
(what the problem was, what they did, what came out, links to code/paper/thesis). Figures go in `images/`
and appear on the project's card on both index.html and topics.html.
