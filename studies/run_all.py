"""Draws every image in images/ from the two files in data/. Run from the repository root: python studies/run_all.py"""
from common import (DIM, PAUSE, RUN, TEXT, box, candles, condense, figure, one_minute, position, save,
                    tick_bars, time_axis)


def one_hour():
    bars = one_minute("09:30", "10:29")
    fig, ax = figure(14, 6)
    candles(ax, bars)
    time_axis(ax, bars, 5)
    ax.set_title("NQ 1-minute, Jan 10 2025, 09:30-10:29 Chicago (60 bars)", color=TEXT)
    save(fig, "01_one_hour_1m.png")


def four_hours():
    bars = one_minute("09:30", "13:29")
    fig, ax = figure(20, 8)
    candles(ax, bars, width=0.7, lw=0.8)
    time_axis(ax, bars, 15)
    ax.set_title("NQ 1-minute, Jan 10 2025, 09:30-13:29 Chicago (240 bars)", color=TEXT)
    save(fig, "02_four_hours_1m.png")


def condensed(n, name):
    bars = condense(one_minute("09:30", "13:29"), n)
    fig, ax = figure(max(5, 3 + n * 1.2), 8)
    candles(ax, bars, width=0.5, lw=2)
    ax.set_xticks(list(range(n)))
    ax.set_xticklabels([f"{s:%H:%M}-{e:%H:%M}" for s, e in zip(bars.start, bars.end)], color="#aaaaaa")
    ax.set_xlim(-0.8, n - 0.2)
    if n == 1:
        r = bars.iloc[0]
        for y, k in [(r.open, "O"), (r.high, "H"), (r.low, "L"), (r.close, "C")]:
            ax.text(0.32, y, f"{k} {y:.2f}", color="#aaaaaa", va="center")
        ax.set_xlim(-1, 1.2)
    ax.set_title(f"The same four hours as {n} candle{'s' if n > 1 else ''}", color=TEXT, fontsize=10)
    save(fig, name)


def three_boxes():
    bars = one_minute("11:15", "11:50")
    fig, ax = figure(14, 8)
    candles(ax, bars, width=0.6)
    time_axis(ax, bars, 5)
    for a, z, colour, label, pad in [("11:25", "11:37", PAUSE, "large  11:25-11:37", 0.5),
                                     ("11:25", "11:29", RUN, "small 1  11:25-11:29", 0.3),
                                     ("11:38", "11:41", RUN, "small 2  11:38-11:41", 0.3)]:
        box(ax, bars, position(bars, a), position(bars, z), colour, label, pad=pad)
    ax.set_title("NQ 1-minute, Jan 10 2025, 11:15-11:50 Chicago: the three loops from the drawing", color=TEXT)
    save(fig, "06_three_boxes_1m.png")


def under_one_minute():
    fig = figure(18, 12)[0]
    fig.clf()
    grid = fig.add_gridspec(2, 2)
    for spot, (a, z, rule, title) in [(grid[0, 0], ("11:25", "11:29", "5s", "Small 1, 5-second bars")),
                                      (grid[0, 1], ("11:38", "11:41", "5s", "Small 2, 5-second bars")),
                                      (grid[1, :], ("11:25", "11:41", "10s", "The whole push, 10-second bars"))]:
        bars = tick_bars(a, z, rule)
        ax = fig.add_subplot(spot)
        candles(ax, bars, lw=0.8)
        time_axis(ax, bars, 12, "%H:%M:%S")
        ax.set_title(f"{title}, {a}-{z} ({len(bars)} bars)", color=TEXT, fontsize=10)
    save(fig, "07_under_one_minute.png", "NQ, Jan 10 2025, built from the ticks")


FIVE_SECOND = "%M:%S"


def runs_and_pauses():
    bars = tick_bars("11:25", "11:29", "5s")
    fig, ax = figure(16, 8)
    candles(ax, bars)
    time_axis(ax, bars, 6, "%H:%M:%S")
    for a, z, colour, label in [("25:40", "26:10", RUN, "run"), ("26:15", "26:35", PAUSE, "mini pause"),
                                ("26:40", "27:10", RUN, "run"), ("27:15", "28:25", PAUSE, "pause"),
                                ("28:45", "29:15", RUN, "run"), ("29:20", "29:55", PAUSE, "pause")]:
        box(ax, bars, position(bars, a, FIVE_SECOND), position(bars, z, FIVE_SECOND), colour, label, pad=0.4)
    ax.set_title("Small 1 at 5-second bars: run, mini pause, run, pause, three red, run, pause", color=TEXT)
    save(fig, "08_runs_and_pauses_5s.png")


def one_larger_run():
    bars = tick_bars("11:25", "11:29", "5s")
    fig, ax = figure(16, 8)
    candles(ax, bars)
    time_axis(ax, bars, 6, "%H:%M:%S")
    for a, z in [("25:40", "26:10"), ("26:15", "26:35"), ("26:40", "27:10")]:
        box(ax, bars, position(bars, a, FIVE_SECOND), position(bars, z, FIVE_SECOND), DIM, lw=1, ls="--")
    for a, z, colour, name in [("25:40", "27:10", RUN, "one larger run"), ("27:15", "29:55", PAUSE, "sideways")]:
        i0, i1 = position(bars, a, FIVE_SECOND), position(bars, z, FIVE_SECOND)
        s = bars.iloc[i0:i1 + 1]
        box(ax, bars, i0, i1, colour, f"{name}: {s.high.max() - s.low.min():.1f} pts, {(i1 - i0 + 1) * 5}s",
            pad=1.0, lw=2.4)
    ax.set_title("Run, mini pause and run read as one larger run; everything to the right is its sideways "
                 "(the smaller boxes dashed)", color=TEXT, fontsize=11)
    save(fig, "09_one_larger_run_5s.png")


def impulse_and_pause():
    bars = one_minute("11:22", "11:44")
    fig, axes = figure(21, 7, cols=3, sharey=True)
    for ax, (name, (impulse, pause)) in zip(axes, [
            ("Small 1", (("11:25", "11:26"), ("11:27", "11:29"))),
            ("Large", (("11:25", "11:30"), ("11:31", "11:37"))),
            ("Small 2", (("11:38", "11:39"), ("11:40", "11:41")))]):
        candles(ax, bars, width=0.6)
        time_axis(ax, bars, 5)
        for (a, z), colour, word, side in [(impulse, RUN, "impulse", "right"), (pause, PAUSE, "pause", "above")]:
            i0, i1 = position(bars, a), position(bars, z)
            s = bars.iloc[i0:i1 + 1]
            box(ax, bars, i0, i1, colour, f"{word} {a}-{z}\n{s.high.max() - s.low.min():.0f} pts, {i1 - i0 + 1} bars",
                pad=0.42, label_side=side)
        ax.set_title(name, color=TEXT)
    save(fig, "10_impulse_and_pause_1m.png", "NQ 1-minute, Jan 10 2025: impulse and pause for each of the three")


if __name__ == "__main__":
    one_hour()
    four_hours()
    condensed(1, "03_four_hours_as_1_candle.png")
    condensed(2, "04_four_hours_as_2_candles.png")
    three_boxes()
    under_one_minute()
    runs_and_pauses()
    one_larger_run()
    impulse_and_pause()
