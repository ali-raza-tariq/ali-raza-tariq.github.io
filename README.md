# ali-raza-tariq.github.io

Personal academic website of Ali Tariq.

## Files
- `index.html`: the whole site (one page)
- `Tariq_CV.pdf`: CV linked from the menu. Replace it with your updated version.
- `photo.jpg`: add a square headshot (about 400x400) with this exact name
- `.nojekyll`: tells GitHub Pages to serve the files as they are

## Publish
1. Create a public repo named `ali-raza-tariq.github.io`.
2. Upload every file in this folder (including `.nojekyll`).
3. Go to Settings > Pages > Deploy from branch > `main` / root.
4. The site goes live at https://ali-raza-tariq.github.io

## Updating
Edit `index.html` on GitHub (pencil icon) and commit. Add new review roles under "Service and talks".

## Automatic citation updates
`.github/workflows/update-citations.yml` runs every Monday. It calls
`scripts/update_citations.py`, which reads counts from OpenAlex by DOI and
updates the numbers marked `data-cite` in `index.html`. Counts only go up.
OpenAlex counts less than Google Scholar, so after the first run the
numbers will rise only once OpenAlex passes the current figure. To set new
Google Scholar numbers, edit them in `index.html` by hand; the script keeps them.
Run it any time: Actions tab > "Update citation counts" > Run workflow.
