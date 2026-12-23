# Portfolio: context for Claude Code

Personal portfolio site for job applications, hosted on GitHub Pages from `rafipoor/rafipoor.github.io`
→ https://rafipoor.github.io/ (repo renamed from `Portfolio` in Dec 2026; local folder is still `Portfolio/`)

## Style rules (from the owner)
- Professional and simple. No animations, effects or JavaScript frameworks.
- Informative and easy to scan; show the full range of work **since undergrad**, not only recent work.
- Plain HTML + CSS only (`index.html`, `timeline.html`, `style.css`), no build step. Must work on phones and print cleanly.
- The owner prefers the version-0 visual style (cards, full descriptions), not a stripped-down list.
- Two views with a "View by: Topic | Timeline" switch. The topic view is the home page (owner, 23 Dec 2026):
  `index.html` (intro + map side by side at the top, then work grouped by area) and `timeline.html` (Journey,
  chronological, newest first). `topics.html` and `map.html` only forward to `index.html` (noindex).
  Both pages open with the same short intro (left) + map (right), then a centred "View by: Topic | Timeline"
  switch (`#views`) under the map; switching lands on `#views` so the map stays above. The intro is deliberately
  short (one paragraph, links, legend) so the map shows on opening. Edit the intro in both files.
  `tools/work_map.py` fills the map and legend on both pages; on timeline.html a dot links to the card there if it
  exists (FSL tools), otherwise to index.html. They share publications, teaching, awards and
  leadership: **edit shared sections in both files**. FSL tool cards appear in both: on the timeline inside
  their period (BENCH and WHIM under DPhil: WHIM was published in 2025 but all the work was done during the DPhil, owner 23 Dec 2026; CSF correction, TBSS pipe, DIVE under postdoc), on the topic page in the
  "Software in FSL" part of the Neuroimaging topic. Keep the card text identical in both.
- Timeline (newest first, owner agreed): each period holds Software in FSL → Research → Publications → Projects → Teaching → Leadership & outreach → Awards (no separate sections below the timeline except Contact).
  Every project has an owner-confirmed period (Dec 2026).
- Topic page categories (owner's choice): Neuroimaging (FSL tools first, then other imaging work),
  Machine learning, Computational neuroscience, Hardware engineering. A project may appear in several.
- Map (top of `index.html`, beside the intro, id `map`; a separate map tab was dropped 22 Dec 2026): a "map of my work" (static inline SVG, no JS); dots link to the cards below it: x = implementation, y = theory,
  one Gaussian-cluster ellipse per category (mean + covariance of its dots, owner wanted "Bayesian clustering" ovals,
  not traced boundaries); overlap projects sit where ellipses overlap. The script reports dots outside their own ellipse and places labels automatically to avoid collisions. Positions are the owner's judgement.
  Edit positions in `tools/work_map.py` and run `python3 tools/work_map.py`; it rewrites the block between
  the WORK-MAP markers in index.html and the HTML legend between the WORK-LEGEND markers. FSL tools use their full names as labels; `|` forces a line break. Category colours were checked for colour-blind separation
  (all pairs): neuroimaging #5a47a8 (methods development = solid outline, applications = dashed; the map splits
  neuroimaging in two, the topic page does not), ML #257de0, comp. neuro #00b894, hardware #f47230; region names are also
  written on the map and each outline has its own dash style, so colour is never the only cue.
- FSL tools are the flagship: BENCH, WHIM, TBSS pipe (author), DIVE (contributor), CSF Partial Volume Correction (formerly PSF; author, not merged).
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
and appear on the project's card on both index.html and timeline.html.
- Source material (slides, raw images) lives in `../Resources/`, outside the repo, so it is never published.
  Crop slide images to the figure (drop slide titles/whitespace), save as `images/<card-id>.png`.
- Card figure markup: `<figure><a href="images/X.png"><img src="images/X.png" alt="…" width height loading="lazy"></a></figure>`
  right after the card's `.when` line; the alt text comes from the owner.
- Use PNG for diagrams, JPEG (quality ~86) for brain images/photos.
- Tool card titles spell the name out for non-specialists: `<span class="tool-name">Full name</span> <span class="tool-abbr">(ABBR)</span>` (owner, Dec 2026).
- Figure captions credit data sources, e.g. "Data: Human Connectome Project".
- PSF was renamed "CSF Partial Volume Correction" (owner, Dec 2026; id stays `psf`).
- A tall figure can show a cropped thumbnail on the card and link to the full image (`X-full.png`), as TBSS pipe does.
- Done: all five FSL tools, BENCH, WHIM, CSF correction, TBSS pipe, DIVE (22 Dec 2026).
- Later: TBSS pipe figure is the fsl-pipe example from the owner's own poster; owner lost the test files and plans to make new TBSS result figures, then replace it.

## Search engines (22 Dec 2026)
- Google Search Console: verified with the file `google4783424c9c73b861.html` at the root (do not delete it).
- `sitemap.xml` (update `lastmod` and add any new page), `robots.txt`, canonical links on index/topics,
  schema.org Person data (JSON-LD) in index.html's head; `map.html` is noindex (it only forwards).
- Owner to do: add the site link to LinkedIn, GitHub, GitLab, Scholar/ORCID, the NDCN profile page, email signature.
