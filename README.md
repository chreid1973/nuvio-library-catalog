# Nuvio Library Catalog by 3HPM

A static catalog-only add-on for Nuvio. No server, Docker or Cloudflare Worker. GitHub Actions reads your cloud-synced library hourly and publishes six rows (movies/series, recent and random). Your existing add-ons supply metadata and streams.

## Setup

**Privacy warning:** GitHub Pages is public. Anyone can see the published saved titles. Account email/password must be repository Actions secrets, never committed. Do not deploy if your library is sensitive. The script publishes only supported IDs, names, types, release information and recognized public TMDB posters. It never publishes raw library records or source addon URLs. Review the source before supplying account credentials; these credentials grant account access beyond the read-only operation performed here.

1. Create a public repository named `nuvio-library-catalog`, or use the template/fork after it is published. Upload all project files including `.github/workflows/sync.yml` (GitHub's browser upload may require creating that hidden-path file separately).
2. In Settings > Secrets and variables > Actions > Secrets, create `NUVIO_EMAIL` and `NUVIO_PASSWORD` with your Nuvio email/password. Password-based login must work; social-only accounts are not supported by this version.
3. In the Variables tab create `PUBLIC_LIBRARY` with value `yes` to explicitly permit public publishing. Optionally set `NUVIO_PROFILE_ID` (default 1, supported range 1–6) and `CATALOG_SORT` (`recent`, `oldest`, `title`, `release`).
4. Settings > Pages > Build and deployment > Source: GitHub Actions. If forked, enable workflows in Actions.
5. Actions > Sync and deploy library > Run workflow. Once successful, open the deployment URL, copy the manifest URL and add it in Nuvio's add-on settings. Enable/reorder the new rows in your home catalog settings.

Example: `https://YOUR-USERNAME.github.io/nuvio-library-catalog/manifest.json`.

The hourly schedule is best effort. GitHub can disable inactive public repository schedules after 60 days; re-enable or run manually. Failed syncs do not replace the last successful site. A successful empty library publishes empty rows. Deleting the Pages deployment removes the active site but does not guarantee removal of copies or caches.

## Limitations

Prototype: synthetic tests only, no live authenticated account or Nuvio client testing yet. TMDB and IMDb IDs are preserved; other IDs are omitted until verified. Posters outside the recognized TMDB image host are omitted. Catalog pagination supports 100-item pages and offsets in increments of 25; client-specific pagination requires testing. Random ordering changes each successful sync. The recently added rows include at most 100 titles each. Release sorting uses the saved release string. No watch history, metadata or stream endpoints. Password login is repeated each run so no rotating refresh token needs persisting. Nuvio may change or restrict its API.

## References

- https://github.com/youngchris29-art/NuvioTV/blob/main/docs/nuvio-cloud-api-reference.md
- https://github.com/nayan8teen/nuvio_library_catalog (API endpoint and public client key reference)
- https://github.com/Stremio/stremio-static-addon-example
- https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages

Independent project, not affiliated with Nuvio.
