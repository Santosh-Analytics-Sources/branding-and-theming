"""
Apache Superset 6.x White-Label Customization Configuration

Change the names, colors and image paths below to match your brand.

Place this file at:
    <your Superset folder>/docker/pythonpath_dev/superset_config_docker.py

How Superset loads it:
    docker/.env sets PYTHONPATH=/app/pythonpath:/app/docker/pythonpath_dev
    docker/pythonpath_dev/superset_config.py automatically imports:
        from superset_config_docker import *
"""

from typing import Any

# =============================================================================
# 1. APP NAME & CLASSIC BRANDING (Flask-AppBuilder + Legacy Compatibility)
# =============================================================================
APP_NAME = "Your Brand"

# Path inside container mapped via docker-compose.override.yml
APP_ICON = "/static/assets/images/custom/logo-dark.svg"

# Where clicking the top-left logo navigates
LOGO_TARGET_PATH = "/superset/welcome/"

# Tooltip shown on hover over the logo
LOGO_TOOLTIP = "Your Brand — Home"

# Optional text rendered to the right of the logo
# (empty because the logo already reads "Your Brand")
LOGO_RIGHT_TEXT = ""

# =============================================================================
# 2. CUSTOM FAVICON (Browser Tab Icon)
# =============================================================================
FAVICONS = [
    {
        "href": "/static/assets/images/custom/favicon.svg",
        "type": "image/svg+xml",
        "rel": "icon",
    }
]

# =============================================================================
# 3. CUSTOM LOADING SPINNER (Inline SVG or Static URL — Zero Frontend Rebuild!)
# =============================================================================
# Option A: Serve from your mounted static folder
CUSTOM_SPINNER_URL = "/static/assets/images/custom/loading-spinner.svg"

# Option B (Alternative): You can also pass raw inline SVG markup to `brandSpinnerSvg`
# in THEME_DEFAULT below. Using `brandSpinnerUrl` keeps the config clean and cacheable.

# =============================================================================
# 4. MODERN UI COLOR THEME (Superset 6.x Ant Design v5 Token System)
# =============================================================================
# Enable Settings -> Themes in the Superset UI for live admin theming
ENABLE_UI_THEME_ADMINISTRATION = True

THEME_DEFAULT: dict[str, Any] = {
    "token": {
        # --- Brand Identity ---
        "brandAppName": "Your Brand",
        "brandLogoAlt": "Your Brand Logo",
        # The navbar is blue in both modes, so both use the white-text logo
        "brandLogoUrl": "/static/assets/images/custom/logo-dark.svg",
        "brandLogoHeight": "36px",
        "brandLogoMargin": "10px 0",
        "brandLogoHref": "/superset/welcome/",
        # --- Custom Loading Animation ---
        "brandSpinnerUrl": CUSTOM_SPINNER_URL,
        "brandSpinnerSvg": None,
        # --- Brand Color Palette ---
        "colorPrimary": "#0369A1",      # Primary buttons, active tabs, highlights
        "colorLink": "#0369A1",         # Links across dashboards & tables
        "colorSuccess": "#047857",      # Positive KPIs, success alerts
        "colorWarning": "#F59E0B",      # Warning badges
        "colorError": "#EF4444",        # Error messages & alerts
        "colorInfo": "#0EA5E9",         # Informational banners
        # --- Surface & Typography ---
        "colorBgLayout": "#EEF5FC",     # Soft sky page background
        # Darker helper text than the default, so it is readable
        "colorTextTertiary": "#5B6776",
        "colorTextPlaceholder": "#667282",
        "colorSuccessText": "#047857",
        "colorSuccessBg": "#E3F8EE",
        "colorSuccessBorder": "#8FDDBB",
        "colorPrimaryBg": "#E0F2FE",
        "colorPrimaryBgHover": "#BAE6FD",
        "borderRadius": 10,
        "fontFamily": "Inter, 'Segoe UI', Helvetica, Arial, sans-serif",
        "fontFamilyCode": "'JetBrains Mono', 'Cascadia Code', monospace",
        "colorEditorSelection": "#D6EEFB",
    },
    "algorithm": "default",
}

# Dark Mode Theme (Automatically switches when user toggles Dark Mode or OS theme!)
# Tip: Set THEME_DARK = None if you want to lock your company portal to Light Mode only.
THEME_DARK: dict[str, Any] = {
    "token": {
        **THEME_DEFAULT["token"],
        "colorPrimary": "#5CBDF8",      # Brighter blue for dark contrast
        "colorLink": "#7DD3FC",
        # Slate-blue surfaces: softer than navy or plain black
        "colorBgBase": "#1E3050",
        "colorBgLayout": "#162540",
        "colorBgContainer": "#1E3050",
        "colorBgElevated": "#293E63",
        "colorBorder": "#48628F",
        "colorBorderSecondary": "#344B73",
        "colorSuccess": "#4ADE9F",
        "colorSuccessText": "#6EE7B7",
        "colorSuccessBg": "#174540",
        "colorSuccessBorder": "#2B7A66",
        "colorTextTertiary": "#B4C2D9",
        "colorTextPlaceholder": "#A3B3CD",
        "colorPrimaryBg": "#1D3C62",
        # Dark text on the bright primary buttons, and light tooltips to match
        "colorTextLightSolid": "#0B1B3B",
        "colorBgSpotlight": "#E6EEF9",
        "colorPrimaryBgHover": "#2F5A8C",
        "colorEditorSelection": "#0A3A8A",
    },
    "algorithm": "dark",
}

# =============================================================================
# 5. CUSTOM CHART & DASHBOARD COLOR PALETTES
#    (Controls data visualizations — separate from UI buttons/navbar!)
# =============================================================================
# Checked for colour-blind separation and contrast on light and navy backgrounds.
# Order matters: neighbouring colours were chosen to stay easy to tell apart.
BRAND_CHART_COLORS = [
    "#0284C7",  # Blue
    "#EA6A00",  # Orange
    "#DB4C86",  # Rose
    "#C2850C",  # Amber
    "#0A9396",  # Teal
    "#CF5F14",  # Burnt Orange
    "#8468F2",  # Violet
    "#159A6B",  # Green
]

EXTRA_CATEGORICAL_COLOR_SCHEMES = [
    {
        "id": "brand_palette",
        "label": "Your Brand Corporate Palette",
        "description": "Official categorical chart colors for Your Brand dashboards",
        "isDefault": True,
        "colors": BRAND_CHART_COLORS,
    },
    # Reuses the built-in ID on purpose: charts already saved with "Superset Colors"
    # get the brand colors without editing each one. Delete this entry to undo it.
    {
        "id": "supersetColors",
        "label": "Superset Colors (Your Brand)",
        "description": "Brand colors for charts saved with the default Superset palette",
        "isDefault": False,
        "colors": BRAND_CHART_COLORS,
    },
]

EXTRA_SEQUENTIAL_COLOR_SCHEMES = [
    {
        "id": "brand_blue_scale",
        "label": "Your Brand Blue Heat Scale",
        "description": "Sequential scale for heatmaps, funnels, and regional maps",
        "isDiverging": False,
        "isDefault": False,
        "colors": ["#E3F3FC", "#B5E0F7", "#7CC8EF", "#38A9DD", "#0284C7", "#075A94", "#04205C"],
    }
]

# =============================================================================
# 6. CLEAN UP THE NAVBAR ENVIRONMENT BADGE
# =============================================================================
# Hides the "development" tag in the navbar when presenting to clients
ENVIRONMENT_TAG_CONFIG = {
    "variable": "SUPERSET_ENV",
    "values": {
        "debug": {"color": "error", "text": "DEBUG"},
        "development": {"color": "processing", "text": ""},
        "production": {"color": "", "text": ""},
    },
}
