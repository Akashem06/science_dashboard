"""
Shared chart style, from the design system tokens.

The style sheets in styles/ are synced from AKSuite/design-system (sync.py), never edited here.

    from lib import plotstyle
    C = plotstyle.use()                 # paper background, token colours, serif labels
    ax.plot(x, y)                       # series take C0, C1 ... from the token palette
    ax.axhline(0, color=C["ink"])       # reference lines use the returned colours
"""

from pathlib import Path

import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib import font_manager

STYLES = Path(__file__).resolve().parents[1] / "styles"   # Synced .mplstyle files live here
FONTS = STYLES / "fonts"                                   # Synced Spectral / Spline Sans Mono TTFs


def _register_fonts():
    # Make the synced TTFs visible to matplotlib, falls back to Georgia if the folder is missing
    for ttf in FONTS.glob("*.ttf"):
        font_manager.fontManager.addfont(str(ttf))


def use(theme="light"):
    """Apply the design system chart style and return its key colours.

    Charts are rendered once as images, so pages use the light theme in both site themes.
    Returns a dict with ink (text, reference lines), soft (secondary lines), grid and paper.
    """
    _register_fonts()
    plt.style.use(STYLES / f"ak-{theme}.mplstyle")
    rc = mpl.rcParams
    return {
        "ink": rc["text.color"],
        "soft": rc["xtick.color"],
        "grid": rc["grid.color"],
        "paper": rc["axes.facecolor"],
    }
