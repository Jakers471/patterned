"""Loading the two data windows and drawing candles and boxes. Every study imports from here."""
from pathlib import Path

import matplotlib
import pandas as pd

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import Rectangle  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
IMAGES = ROOT / "images"
DAY = "2025-01-10"

BG, GRID, SPINE, TEXT, AXIS = "#111111", "#222222", "#333333", "#dddddd", "#aaaaaa"
UP, DOWN = "#4caf50", "#e05050"
RUN, PAUSE, DIM = "#4fc3f7", "#ff9f1c", "#5a5a5a"

# The 1-minute file stamps each bar with the minute it closed, so the bar labelled 11:26 traded from 11:25 to 11:26.
# The tick file is the same market with a different roll adjustment: its prices sit 320.5 points below.
# Both corrections were found by matching the ticks' own 1-minute bars to the file's, which agree to the quarter point.
TICK_TIME_SHIFT = pd.Timedelta("1min")
TICK_PRICE_SHIFT = 320.5


def one_minute(start, end):
    """1-minute bars between two Chicago clock times on the study day, labelled by close time."""
    d = pd.read_csv(ROOT / "data" / "nq_1m_2025-01-10_0930-1329.csv", index_col="time")
    d.index = pd.to_datetime(d.index, utc=True).tz_convert("America/Chicago")
    return d.loc[f"{DAY} {start}":f"{DAY} {end}"]


def ticks():
    """Every trade of the tick window, shifted to line up with the 1-minute chart."""
    t = pd.read_csv(ROOT / "data" / "nq_ticks_2025-01-10_1120-1145.csv", index_col="time")
    t.index = pd.to_datetime(t.index, utc=True, format="ISO8601").tz_convert("America/Chicago") + TICK_TIME_SHIFT
    t["price"] += TICK_PRICE_SHIFT
    return t


def tick_bars(start, end, rule):
    """Bars of a given length (such as '5s') built from the ticks between two clock times, ends included."""
    t = ticks().loc[f"{DAY} {start}":f"{DAY} {end}:59.999"]
    return t["price"].resample(rule, label="left").ohlc().dropna()


def condense(bars, n):
    """The bars cut into n equal groups, each made into one candle."""
    group = [i * n // len(bars) for i in range(len(bars))]
    out = bars.groupby(group).agg(open=("open", "first"), high=("high", "max"), low=("low", "min"),
                                  close=("close", "last"), volume=("volume", "sum"))
    out["start"] = [bars.index[[g == i for g in group]][0] for i in out.index]
    out["end"] = [bars.index[[g == i for g in group]][-1] for i in out.index]
    return out


def figure(width, height, cols=1, sharey=False):
    fig, axes = plt.subplots(1, cols, figsize=(width, height), facecolor=BG, sharey=sharey)
    return fig, axes


def candles(ax, bars, width=0.65, lw=1.0):
    """Up candles hollow, down candles filled, so colour is never the only cue."""
    ax.set_facecolor(BG)
    for i, (_, r) in enumerate(bars.iterrows()):
        up = r.close >= r.open
        c = UP if up else DOWN
        ax.vlines(i, r.low, r.high, color=c, lw=lw)
        ax.bar(i, max(abs(r.close - r.open), 0.25), bottom=min(r.open, r.close), width=width,
               color="none" if up else c, edgecolor=c, lw=lw)
    ax.set_xlim(-1, len(bars))
    ax.tick_params(colors=AXIS)
    for s in ax.spines.values():
        s.set_color(SPINE)
    ax.grid(color=GRID)


def time_axis(ax, bars, every, fmt="%H:%M"):
    ticks_at = list(range(0, len(bars), every))
    ax.set_xticks(ticks_at)
    ax.set_xticklabels([bars.index[i].strftime(fmt) for i in ticks_at], color=AXIS, fontsize=8)


def box(ax, bars, first, last, colour, label=None, pad=0.45, lw=2.0, ls="-", label_side="above"):
    """A box from bar `first` to bar `last` (positions), as high as their highest high and as low as their lowest low.
    Returns its height in points and its length in bars."""
    s = bars.iloc[first:last + 1]
    lo, hi = s.low.min(), s.high.max()
    ax.add_patch(Rectangle((first - pad, lo - pad), last - first + 2 * pad, hi - lo + 2 * pad,
                           fill=False, ec=colour, lw=lw, ls=ls))
    if label:
        if label_side == "above":
            ax.text(first - pad, hi + pad + 0.6, label, color=colour, fontsize=9, va="bottom")
        else:
            ax.text(last + 0.6, lo, label, color=colour, fontsize=9, va="bottom")
    return hi - lo, last - first + 1


def position(bars, clock, fmt="%H:%M"):
    """Where a clock time such as '11:25' falls among the bars."""
    return list(bars.index.strftime(fmt)).index(clock)


def save(fig, name, title=None):
    if title:
        fig.suptitle(title, color=TEXT)
    fig.tight_layout()
    IMAGES.mkdir(exist_ok=True)
    fig.savefig(IMAGES / name, dpi=110, facecolor=BG)
    plt.close(fig)
