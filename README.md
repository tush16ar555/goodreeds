# goodreeds

An interactive, multi-page dashboard of **13,525 Goodreads works by 5,554 authors** (490M ratings), plus an animated walkthrough that explains every button and feature.

Everything runs in the browser as static files: no build step, no server code.

**Forks are welcome.** Fork it, point it at your own Goodreads export, restyle it, add pages, or send a pull request. See [Contributing](#contributing).

## What's inside

| Path | What it is |
|---|---|
| `index.html` | Landing page linking the dashboard and the walkthrough |
| `visual_board.html` | The whole dashboard as one self-contained page, with the data built in. Download it and double-click: no server needed |
| `dashboard/` | The dashboard: `index.html`, plus the pre-aggregated `data.json` and `desc.json` it loads |
| `walkthrough/` | "Project status": a 62-step animated tour of every control |
| `data/` | The source `goodreads_works.csv` and `goodreads_data_dictionary.csv` |
| `scripts/prep.py` | Rebuilds `dashboard/data.json` and `dashboard/desc.json` from the CSV |

## The dashboard

Eleven linked pages that share one filter strip (year, genre, author, rating band, page band, minimum ratings). Brushing or clicking any chart filters every other page, and the URL keeps the current view so it can be shared.

1. **Overview**: headline figures with decade sparklines, a stacked publication timeline you can brush, and a "story of the dataset" panel that writes insights from the current filters.
2. **Ratings**: rating-against-popularity quadrants (hidden gems, crowd favourites, overhyped, niche), star mix by genre, rating and polarisation histograms, a Bayesian what-if ranking slider and an anomaly spotlight.
3. **Genres**: genre and author treemap, co-occurrence heatmap, streamgraph of genre share over time.
4. **Authors**: leaderboard by volume, quality or consistency; author profiles with a career timeline.
5. **Book network**: force-directed graph built from `similar_books`.
6. **Time & length**: page count against rating hexbin with a "sweet spot" band, works per decade.
7. **Reader signals**: text-review rates and a description word cloud by rating band.
8. **Find my next book**: pick three books you liked and get ranked suggestions with reasons.
9. **Compare**: two to four books, authors or genres side by side.
10. **Data quality**: missing values by field and genre.
11. **About this data**: definitions of every derived metric.

Every book also gets its own detail page. Extras: Ctrl K search, presentation mode, light and dark themes, and CSV or PNG export of any chart.

## Run it locally

The quickest way: download `visual_board.html` and open it in your browser. It carries its own data.

The `dashboard/` version loads its JSON with `fetch`, so serve the folder rather than opening the file directly:

```bash
git clone https://github.com/tush16ar555/goodreeds.git
cd goodreeds
python3 -m http.server 8000
# open http://localhost:8000
```

To publish it, turn on **GitHub Pages** for your fork (Settings, Pages, deploy from the `main` branch root).

## Rebuild the data

```bash
pip install pandas numpy
python3 scripts/prep.py data/goodreads_works.csv dashboard
```

`visual_board.html` is the same page with both JSON files embedded; regenerate it after rebuilding the data.

This merges genre tags into ten groups, maps similar-book links to works inside the file, computes the description vocabulary by rating band, and writes `data.json` and `desc.json`.

## Notes on the data

- Only the works table is included. The data dictionary also describes a reviews table (reading dates, review text, spoilers, helpful votes). Add it and the Reader signals page can grow those views.
- Genre tags always come in fixed bundles (for example, fantasy with paranormal), so they are merged into ten groups.
- Cover images in the CSV link to an external host. The dashboard draws generated covers instead.
- The book data comes from Goodreads. The MIT licence covers the code in this repository, not the Goodreads data. Check the data's original terms before reusing it.

## Contributing

Ideas that would make good forks or pull requests:

- Add the reviews table and build reading-duration, helpfulness and spoiler views.
- Swap in your own Goodreads library export.
- New chart pages, translations, or accessibility improvements.

Open an issue to discuss a larger change, or just fork and go.

## Licence

Code: [MIT](LICENSE).
