# Apache Superset Branding and Theming

Put your own name, logo, browser icon, loading spinner, sign-in page and colours on Apache Superset. You don't edit Superset's source code or rebuild its frontend.

Tested with **Superset 6.1.0**, Docker Desktop and Windows 11.

![Default Superset compared with a custom brand](docs/default-vs-custom.png)

## What you get

- Your logo, app name, favicon and loading spinner
- A branded sign-in page and navbar
- Light and dark themes
- Your own colours inside charts
- The current section stays highlighted in the navbar, even with a dashboard open

The files use a sample brand called **Your Brand**. Replace it with yours.

## Quick start

1. Click **Code → Download ZIP** and extract it.
2. Copy `custom_assets` and `custom_templates` into your Superset folder.
3. Copy `docker/pythonpath_dev/superset_config_docker.py` into the same folder in your Superset. If you already have this file, merge the two.
4. Copy `docker-compose.override.yml` into your Superset folder. **If you already have one, don't replace it.** Add the `volumes` lines to yours.
5. Open Command Prompt in your Superset folder and run:

   ```bat
   docker compose -f docker-compose-non-dev.yml -f docker-compose.override.yml up -d --no-deps --no-build --force-recreate superset superset-worker
   ```

   Or double-click `windows-tools/apply-branding.bat`, which finds the right compose file for you.
6. Wait about 30 seconds, open <http://localhost:8088> and press **Ctrl + Shift + R**.

Superset should already be set up and have run at least once. If you started it with a different compose file, use that name in step 5. `docker compose ls` shows it.

**New to this?** Follow the [step-by-step guide](SETUP_GUIDE.md). It explains what to do and why, including backup, troubleshooting and undo.

## Animated guide

Download the repo and open `interactive/superset-theme-explorer.html` in your browser. It shows how the setup works, compares default and custom branding, and lets you try your own name and colours.

## What's inside

| Path | What it is |
|---|---|
| `SETUP_GUIDE.md` | Step-by-step guide |
| `custom_assets/` | Logo, favicon, spinner, sign-in images and `brand-theme.css` |
| `custom_templates/` | Loads the CSS and marks the current section |
| `docker/pythonpath_dev/` | The Superset config: name, themes and chart colours |
| `docker-compose.override.yml` | Shares the folders with the containers |
| `windows-tools/` | Double-click files for backup and apply |
| `themes/` | Light and dark themes to paste into **Settings → Themes** |
| `examples/` | More examples: another brand, an inline spinner, more palettes |
| `data/` | Made-up sales data for trying the chart colours |
| `interactive/` | The animated guide |

## Good to know

- The `supersetColors` entry in the config also recolours existing charts that use Superset's default palette. Delete it if you don't want that.
- `custom_templates/head_custom_extra.html` and `brand-theme.css` depend on Superset's page structure. Check them after upgrading Superset.
- Never publish database backups. They contain accounts and saved connections.

The images in `interactive/default-superset/` belong to the Apache Superset project. See the [notice there](interactive/default-superset/README.md). This project is not affiliated with the Apache Software Foundation.
