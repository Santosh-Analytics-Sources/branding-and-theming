"""
More branding examples for Apache Superset 6.x.

Copy the parts you want into superset_config_docker.py. The brands are made up.
"""

# =============================================================================
# EXAMPLE 1: FinTrack Analytics (Green FinTech Brand)
# =============================================================================
EXAMPLE_1_CONFIG = {
    "APP_NAME": "FinTrack Analytics",
    "APP_ICON": "/static/assets/images/custom/fintrack-logo.svg",
    "LOGO_TARGET_PATH": "/dashboard/list/",
    "LOGO_TOOLTIP": "FinTrack Executive Dashboards",
    "FAVICONS": [
        {
            "href": "/static/assets/images/custom/fintrack-favicon.svg",
            "type": "image/svg+xml",
            "rel": "icon",
        }
    ],
    "THEME_DEFAULT": {
        "token": {
            "brandAppName": "FinTrack Analytics",
            "brandLogoUrl": "/static/assets/images/custom/fintrack-logo.svg",
            "brandLogoHref": "/dashboard/list/",
            "brandLogoHeight": "26px",
            "colorPrimary": "#059669",      # Emerald Green
            "colorLink": "#059669",
            "colorSuccess": "#10B981",
            "borderRadius": 6,
        },
        "algorithm": "default",
    },
    # Locking the portal to Light Mode only :
    "THEME_DARK": None,
}

# =============================================================================
# EXAMPLE 2: Inline SVG Spinner (Zero External Asset File!)
# =============================================================================
INLINE_PULSE_SVG = """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48" width="48" height="48">
  <circle cx="24" cy="24" r="18" fill="none" stroke="#059669" stroke-width="4" stroke-dasharray="85 28">
    <animateTransform attributeName="transform" type="rotate"
      from="0 24 24" to="360 24 24" dur="0.8s" repeatCount="indefinite"/>
  </circle>
</svg>
""".strip()

EXAMPLE_2_THEME_TOKEN_SNIPPET = {
    "brandSpinnerUrl": None,
    "brandSpinnerSvg": INLINE_PULSE_SVG,
}

# =============================================================================
# EXAMPLE 3: Custom Colorblind-Safe Categorical + Diverging Palettes
# =============================================================================
EXTRA_CATEGORICAL_COLOR_SCHEMES = [
    {
        "id": "okabe_ito_accessible",
        "label": "Accessible Brand Palette (Colorblind-Safe)",
        "description": "High-contrast categorical palette safe for deuteranopia/protanopia",
        "isDefault": True,
        "colors": [
            "#0072B2",  # Blue
            "#E69F00",  # Orange
            "#009E73",  # Bluish Green
            "#CC79A7",  # Reddish Purple
            "#56B4E9",  # Sky Blue
            "#D55E00",  # Vermilion
            "#F0E442",  # Yellow
            "#334155",  # Slate
        ],
    }
]

EXTRA_SEQUENTIAL_COLOR_SCHEMES = [
    {
        "id": "profit_loss_diverging",
        "label": "Profit vs Loss Diverging Scale",
        "description": "Red for negative margins, neutral center, emerald for high profit",
        "isDiverging": True,
        "isDefault": False,
        "colors": [
            "#DC2626",
            "#F87171",
            "#FCA5A5",
            "#F1F5F9",
            "#6EE7B7",
            "#10B981",
            "#047857",
        ],
    }
]
