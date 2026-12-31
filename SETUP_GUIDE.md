# Superset Branding: Step-by-Step Guide (Windows)

This guide puts your name, logo, favicon, loading spinner, login page and colours on Superset, using **File Explorer, Notepad, Docker Desktop and your browser**. Step 7 also has a Command Prompt option, if you prefer it.

Tested with Superset 6.1.0 on Windows 11. The examples use `C:\superset` as the Superset folder. Use your own path instead.

The files come with a sample brand called **Your Brand**. Follow the steps once to see it working, then see [Use your own brand](#use-your-own-brand).

Each step has three parts: **Do**, **Why** and **How it works**.

## The idea in one minute

Superset runs inside a Docker container, which is like a sealed box with its own files. Your logo is on Windows, outside the box. So there are three jobs:

1. **Share** your files with the container.
2. **Tell** Superset where they are and which colours to use.
3. **Recreate** the container so it picks up both.

You don't edit Superset's source code or rebuild its frontend.

---

## Step 1: Get ready

**Do:**

1. Open **Docker Desktop**. In **Containers**, check that `superset_app` is running. If not, click the **Start** button on your Superset project.
2. Open the GitHub repo in your browser, click **Code → Download ZIP**, then right-click the ZIP and choose **Extract All**.
3. Open two **File Explorer** windows side by side:
   - **Left:** the extracted `branding-and-theming-main` folder. If it only contains another folder with the same name, open that one
   - **Right:** your Superset folder, `C:\superset`
4. In File Explorer, turn on **View → Show → File name extensions**.

**Why:** Most steps are just copying from left to right. Extensions must be visible, because `name.yml` and `name.yml.txt` look the same when they are hidden, and Superset won't find the second one.

---

## Step 2: Back up

**Do:**

1. In the **right** window, click `docker-compose.override.yml`, then press **Ctrl + C** and **Ctrl + V**. Windows creates `docker-compose.override - Copy.yml`. If you don't have this file, skip this part.
2. In the **left** window, open `windows-tools` and double-click **`backup-database.bat`**. A folder opens with your backup inside.

If Windows shows "Windows protected your PC", click **More info → Run anyway**. You can right-click the file and open it in Notepad first to see what it does.

**Why:** The override file can hold your own settings, and you will edit it in Step 6. The database holds your dashboards, charts and users.

> Keep the database backup private. It contains user accounts and saved connections.

---

## Step 3: Copy the logo and images

**Do:** In the **left** window, click the `custom_assets` folder and press **Ctrl + C**. In the **right** window, press **Ctrl + V**.

You should now have `C:\superset\custom_assets` with 7 files:

| File | Used for |
|---|---|
| `logo-dark.svg` | Navbar logo with white text |
| `logo-light.svg` | Dark-text version, for a light navbar |
| `favicon.svg` | Browser tab icon |
| `loading-spinner.svg` | Loading animation |
| `badge.svg`, `login-bg.svg` | Sign-in page logo and background |
| `brand-theme.css` | Styling for the navbar, sign-in page and cards |

**Why:** Superset needs these files close to its own folder, so Step 6 can share them.

To use your own images, see [Use your own brand](#use-your-own-brand).

---

## Step 4: Copy the config file

**Do:**

1. In the **left** window, open `docker`, then `pythonpath_dev`, and copy `superset_config_docker.py`.
2. In the **right** window, open the same folders, `docker` then `pythonpath_dev`, and paste it there.

To look inside, right-click it and choose **Open with → Notepad** (or VS Code).

**Why:** This file tells Superset your app name, logo and colours.

**How it works:** Superset's own `superset_config.py` already contains the line `from superset_config_docker import *`. A file with exactly that name is loaded automatically, so your main config stays unchanged.

| Setting | What it controls |
|---|---|
| `APP_NAME` | The application name |
| `FAVICONS` | The browser tab icon |
| `brandLogoUrl` | The navbar logo. Both modes use the white-text logo, because the navbar is always blue |
| `brandLogoHeight`, `brandLogoMargin` | The logo's size and spacing |
| `brandSpinnerUrl` | The loading animation |
| `colorPrimary`, `colorLink` | Button and link colours |
| `THEME_DARK` | The dark mode colours |
| `EXTRA_CATEGORICAL_COLOR_SCHEMES` | Colours inside charts, separate from the buttons and menus |

---

## Step 5: Copy the custom template

**Do:** Copy the `custom_templates` folder from the **left** window and paste it in the **right** one, next to `custom_assets`.

**Why:** Theme settings can't change the sign-in page or highlight the current menu section. This folder contains `head_custom_extra.html`, which does two things:

- Loads `brand-theme.css` on every page
- Marks which section you are in, so the navbar can highlight it, even when a dashboard is open

**How it works:** Superset includes an empty file with this name on every page, made for custom code. In the next step you replace it with yours.

---

## Step 6: Share the folders with the container

**Do:** This is the only step where you edit a file.

**If you already have `docker-compose.override.yml`:** right-click it, choose **Open with → Notepad**, and add the `volumes` lines under `superset` and `superset-worker`. Leave everything else as it is. Those two sections should look like this:

```yaml
  superset:
    # keep any lines you already have here
    volumes:
      - ./custom_assets:/app/superset/static/assets/images/custom:ro
      - ./custom_templates/head_custom_extra.html:/app/superset/templates/head_custom_extra.html:ro
```

```yaml
  superset-worker:
    # keep any lines you already have here
    volumes:
      - ./custom_assets:/app/superset/static/assets/images/custom:ro
```

If a section already has `volumes`, add these lines to its list. Press **Ctrl + S** to save.

**If you don't have this file:** copy `docker-compose.override.yml` from the **left** window and paste it in the **right** one.

> Use spaces, not tabs, and indent `volumes` by four spaces.

**Why:** The container can't see your folders until you share them. Without this step the logo would be a broken image.

**How it works:** Each line has three parts, separated by colons:

| Part | Meaning |
|---|---|
| `./custom_assets` | The folder on Windows |
| `/app/superset/static/assets/images/custom` | Where it appears in the container |
| `ro` | Read-only: the container can't change your files |

The separate `custom` folder matters. Sharing straight to `images` would hide Superset's built-in icons.

---

## Step 7: Apply the changes

**Do:** Choose one option. Both do the same job.

**Option A: double-click.** In the **left** window, open `windows-tools` and double-click **`apply-branding.bat`**. Wait for **Done**. It took about 30 seconds in testing.

**Option B: Command Prompt.**

1. Press the **Windows** key, type `cmd` and press **Enter**.
2. Go to your Superset folder:

   ```bat
   cd /d C:\superset
   ```

3. Recreate the two containers. Paste this as one line:

   ```bat
   docker compose -f docker-compose-non-dev.yml -f docker-compose.override.yml up -d --no-deps --no-build --force-recreate superset superset-worker
   ```

4. Wait about 30 seconds after it says `Started`.

> Superset has more than one main compose file. Run `docker compose ls` and look under **CONFIG FILES** to see which one yours uses. If it isn't `docker-compose-non-dev.yml`, put your file's name in the command. Option A finds it for you.

| Part of the command | Meaning |
|---|---|
| `-f ...` | The compose files to use: Superset's own, then yours |
| `up -d` | Start in the background |
| `--no-deps` | Leave the database and other containers alone |
| `--no-build` | Use the Superset image you already have |
| `--force-recreate` | Replace the old containers with new ones |
| `superset superset-worker` | Only these two |

**Why:** The Restart button in Docker Desktop isn't enough this time. Shared folders are fixed when a container is created, so new ones need a new container, and Docker Desktop has no button for that.

**How it works:** With Option A, the black window shows three stages:

1. **Checking** your compose files. If the spacing in Step 6 is wrong, it stops here and changes nothing.
2. **Recreating** the `superset_app` and `superset_worker` containers. It finds the compose files Superset was started with, so you don't need to know their names.
3. **Waiting** until Superset is ready.

Your dashboards are safe, because they live in the database, not in these containers. Both options also skip Superset's setup step, which could reload the example dashboards and overwrite your edits to them.

---

## Step 8: Check that it worked

**Do:** Open <http://localhost:8088> and press **Ctrl + Shift + R**.

- [ ] Your badge on the sign-in page
- [ ] Your logo at the top left and your icon on the browser tab
- [ ] The current section highlighted in white, including when a dashboard is open
- [ ] Slate-blue dark mode
- [ ] "Your Brand Corporate Palette" in a new chart's colour scheme list

**If something is missing, find out which step to repeat:**

| Check | If it fails |
|---|---|
| Open <http://localhost:8088/static/assets/images/custom/logo-dark.svg>. You should see the logo | Repeat Steps 3, 6 and 7 |
| The browser tab says "Your Brand" | Repeat Step 4, then Step 7 |

You can also look inside the container: in **Docker Desktop**, click `superset_app`, open the **Files** tab, and go to `app/superset/static/assets/images/custom`.

**Why press Ctrl + Shift + R:** Browsers keep old copies of images. This makes the browser download them again.

---

## If something goes wrong

| Problem | Likely cause | Fix |
|---|---|---|
| "Docker is not running" | Docker Desktop is closed | Open it, wait until it is ready, then repeat Step 7 |
| "There is a mistake in docker-compose.override.yml" | Spacing, or a tab instead of spaces | Fix it in Notepad, then repeat Step 7 |
| Broken logo image | The folder isn't shared | Repeat Steps 6 and 7 |
| Old Superset logo and name | The config isn't loaded | Check the file name and folder in Step 4 |
| Old favicon | Browser cache | Close the tab, or try a private window |
| Old colours right after applying | Superset keeps page settings for about a minute | Wait a minute, then press Ctrl + Shift + R |
| Charts on a saved dashboard keep old colours | The dashboard stores a fixed colour for each label | Edit the dashboard, choose the palette under **Edit properties**, and save |
| Logo is right but colours are wrong | A theme set in **Settings → Themes** overrides the config | Change or unset the system theme there |
| Superset doesn't start | A mistake in the config file | In Docker Desktop, click `superset_app` and read the **Logs** tab |

## Use your own brand

Edit the copies in your Superset folder.

| To change | Edit |
|---|---|
| Logo, icon, spinner, sign-in images | Replace the files in `custom_assets` and **keep the same names**. For a PNG, also update the file name in `superset_config_docker.py` or `brand-theme.css` |
| App name | Replace every `Your Brand` in `superset_config_docker.py` |
| Button and link colours | `colorPrimary` and `colorLink`, in both `THEME_DEFAULT` and `THEME_DARK` |
| Navbar colours | The `--brand-` colours at the top of `brand-theme.css` |
| Chart colours | `BRAND_CHART_COLORS` in `superset_config_docker.py` |

The navbar is dark, so use a logo with light text. To try colours first, open `interactive/superset-theme-explorer.html` in your browser. Its **Simulator** tab writes the settings for you.

Then apply your edits as shown below.

## Making changes later

Edit the copies in your Superset folder, not the ones you downloaded.

| You changed | Then do this |
|---|---|
| An image, same file name | Ctrl + Shift + R |
| `brand-theme.css` | Raise the `v=` number in `head_custom_extra.html`, then double-click `apply-branding.bat` |
| `superset_config_docker.py` | In Docker Desktop, restart `superset_app` and `superset_worker` |
| `docker-compose.override.yml` | Double-click `apply-branding.bat` |

## How to undo everything

1. In your Superset folder, delete `docker-compose.override.yml`. Then rename `docker-compose.override - Copy.yml`, your copy from Step 2, to `docker-compose.override.yml`. **If you had no override file before Step 6**, don't delete it. Open it in Notepad and replace everything with `services: {}`.
2. In `docker\pythonpath_dev`, delete `superset_config_docker.py`.
3. Double-click `apply-branding.bat`.

Superset goes back to its default look, and your dashboards aren't affected. A chart saved with the "Your Brand" palette will need a new colour scheme.
