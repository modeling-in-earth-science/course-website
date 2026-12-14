# Numerical Modeling in Earth Science: course website

Built with [Quarto](https://quarto.org). Every push to `main` rebuilds and
publishes the site (see `.github/workflows/publish.yml`).

## Post an announcement

1. Copy `announcements/_TEMPLATE.md` to a new file, e.g. `announcements/2027-02-01-week4.md`.
   (The date in the name just keeps the folder tidy. The `date:` line is what sorts them.)
2. Fill in `title`, `date`, and the text below the second `---`. Markdown works: **bold**, lists, links.
3. Commit and push. The site updates in a minute or two.

You can do all of this on github.com: open the `announcements` folder, choose
**Add file > Create new file**, paste the template, and commit.

Options in the header: `pinned: true` keeps it at the top; `draft: true` hides it.
The newest 5 show on the front page; older ones fold into "Older announcements".
Posts from the last 5 days get a "New" badge automatically.

## Change the schedule

Edit `schedule.yml`. Week dates come from `first-monday`; give a week its own
`dates:` to shift it (spring break). Add a button with:

```yaml
    links:
      - text: Week 5 notebook
        href: notebooks/week05_nonlinear.html   # leave href out to show "soon"
```

The "This week" box on the home page and the highlighted row on the schedule
page update by themselves each day.

## Add a notebook

Drop the `.ipynb` into `notebooks/`. It is shown as saved (never re-run), so save
it with the outputs you want students to see. One catch: start a section with
`***` instead of `---` for a horizontal rule. Quarto reads a `---` pair as page
settings and the build fails.

## Preview on your laptop (optional)

Install Quarto, then from this folder in an Anaconda Prompt:

```
python scripts/build_pages.py
quarto preview
```

## Files

| file | what it is |
|---|---|
| `index.qmd`, `schedule.qmd`, `syllabus.qmd`, `notebooks.qmd` | the pages |
| `_hero.md` | the course title band at the top of each page (course number, room, times) |
| `announcements/` | one file per announcement |
| `schedule.yml` | the week-by-week schedule |
| `assets/course.scss` | colors, fonts, widths. `max-width: 1600px` sets the page width |
| `scripts/build_pages.py` | turns announcements and schedule into page sections (runs automatically) |
| `_quarto.yml` | site settings and the navigation bar |

## Looks

The base style is `assets/course.scss`. Three alternate skins sit on top of it:
`assets/skin-slides.scss`, `assets/skin-plain.scss`, `assets/skin-bold.scss`.
Preview one with `quarto preview --profile slides` (or plain, bold). To make one
the real look, add it to the `theme:` line in `_quarto.yml`, e.g.
`theme: [cosmo, assets/course.scss, assets/skin-slides.scss]`.
