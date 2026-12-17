# Stair step studies

Notes and pictures from one conversation about teaching a machine to read a chart the way Jake reads it. It has two
parts: what Jake explained, in his terms, and what Claude understands from it. Then come the studies, done on one push
in NQ on 10 January 2025, from 1-minute bars down to 5-second bars built from the trades.

Nothing here is an algorithm yet. Every box in these pictures was placed by hand, from Jake's drawing and his
description, so the boxes are the target a machine would have to learn. They are not the output of a working method.

## What Jake explained

In his own words as closely as possible, grouped by subject.

### How he reads a chart

- Reading a chart is subjective and has no hard, fine lines. Things cut through other things.
- The pattern is drawing boxes. A box measures one of three things: an impulse up, an impulse down, or a sideways
  consolidation.
- It is fractal. On any time frame he sees several time frames at once. Put simply, three sizes of box on one chart.
- The boxes of the different sizes are not always cohesive. They overlap and disagree.
- It does not matter which time frame or scale you look at. The same thing is there.

### What he is looking for

- A stair step: vertical, horizontal, vertical, horizontal. Chop to trend, trend to chop, chop to trend.
- More exactly: a trending move followed by a consolidation that stays up near the high of the move before it.
- Stair steps show on many time frames at once, at different points. One scale can be at the start of an impulse
  while another is mid-consolidation.
- History matters. A staircase can break down on one time frame and restart on another. A smaller staircase can
  decay, or reverse completely, while the consolidation on the higher time frame still holds.
- Sometimes it is not clean. Sometimes it looks cleaner on a different time frame.
- The consolidation does not have to be flat. It can dip 30%. A stronger step might only dip 20%. A 40% dip can be
  fine if the move before it was large. These things weigh against each other.

### Why a lower scale shows it better

- Two candles up and two sideways on the 5-minute is a stair step, but his eye does not fully trust it. On a
  5-second chart the same move is something like 80 candles up with small pullbacks inside, then 50 to 80 candles
  sideways. There is more substance, so it looks cleaner.

### How a machine should and should not do it

- No arbitrary labels, numbers, thresholds or cutoffs. "Only boxes of 20 candles or more", "boxes start at swing
  points" and rules like that are someone deciding, not his eye.
- Learning from examples is better than hard-coded rules, because his rules cannot be written down without
  exceptions piling up.
- A model learns from something, so it needs price data with his boxes drawn over it.
- He can hand-pick examples, or build synthetic ones. They have to be realistic.
- If every example has the same number of bars, the model will learn the bar count as part of the pattern. So
  the length has to vary. The variations are endless: the same shape, but price and time shift and the reading shifts.
- Ideally it would start from the smallest unit, a single trade or quote, over a date range, and build up whatever
  it needs from there, rather than being handed time frames.
- His own idea, near the end of the voice conversation: build the simplest version first. Condense any stretch of
  trades down to as few candles as possible, two up and two sideways, of any size. The pattern can be replicated with
  minimal candles. That is where these studies started: four hours as one candle, then two.

### What the studies added (from the pictures)

- In his drawing (`images/05_jake_drawing.jpg`) there are three up moves. Two are smaller. One is larger, and it
  holds more of the consolidation.
- They are not impulses. Each one is an impulse with a pause.
- The whole picture is really one push in his head, because none of the consolidations are long, not even the large one.
- On the first small one he counts the third up bar as part of the consolidation, not the impulse.
- At 5-second bars, a run then a mini pause is the same signature as on the 1-minute. So is the run up after the
  three big red candles, then a pause.
- Size awareness: a run and its pause have to match in size and in time. A huge run with a tiny pause means the pause
  is still part of the run. A small run with a large pause is not clean.
- So the first run, its mini pause and the second run, from the low of run 1 to the top of run 2, are one larger
  run. The sideways after it can be all the rest of the price action to the right.
- If that sideways went on for another 100 bars, the pattern would look bad. He would then look at a higher time
  frame, to match the length of the consolidation to a run up of comparable size.

## How Claude understands it

The part that is understood well enough to state:

1. **The unit is a run and its pause, not a box on its own.** An impulse box and a sideways box only mean something
   as a pair. A stair step is pairs repeating, each pause holding near the top of its run.

2. **A pause belongs to the run it matches.** Each run and pause is compared in two ways, how far price went (points)
   and how long it took (time or bars).
   - If the pause is much smaller than the run, it is not a step. It is a wobble inside the run, and the run carries
     on through it. This is what happened to the mini pause.
   - If the pause is much larger than the run, the run is the wobble. It and the start of the pause blur into one
     piece, and the pause needs a larger run to pair with.
   - In both cases the answer is the same: go up a scale until the run and the pause are a match.

3. **Scale is found, not chosen.** Nobody picks the time frame. The scale of a step is whatever size of run matches
   its pause. That is why the same push is one push at one scale, three steps at another, and six at another, and why
   boxes of different sizes overlap instead of nesting neatly.

4. **A pause starts where the push loses its steepness, not where the colour changes.** The third green bar of small 1
   still went up, but its body was small. It was already part of the pause.

5. **A lower scale is evidence, not a different answer.** A step seen as four 1-minute bars is the same step as fifty
   5-second bars. The finer view shows whether the run had substance (many bars, small pullbacks) or was two fat
   candles hiding nothing.

6. **No cutoffs.** "Matched" is a comparison: pause against run, in price and in time. It can be shown as a number
   (say the pause's range divided by the run's, and its duration divided by the run's) rather than turned into yes or
   no by a line someone drew. Where a decision is truly needed, it should be learned from Jake's own examples, not set
   by hand.

What the measured examples show (see the table under study 10): in the three 1-minute pairs, the pause took about as
long as the run, while covering a quarter to two thirds of its price range. At 5 seconds, the mini pause that was
absorbed covered about 7 points against runs of about 24. The larger run and its sideways were 41 points in 95 seconds
against 25 points in 165 seconds. That is one push, so it shows the idea, not a rule.

Still open:

- How close is "matched"? Jake's eye decides. A machine needs his examples to learn it.
- How the pause's depth (the 20 / 30 / 40% dip) trades against the run's strength, and against time.
- What "stays near the high" means when the pause drifts up, as the large pause here did, or dips.
- What a stair step on one scale means while a smaller one inside it breaks down. Jake described it. None of the
  studies here shows it.
- Impulses down and stair steps down. Everything here is one push up.

### How a machine could be taught this (as discussed, not built)

- Do not ask it for boxes directly. Any stretch of price has dozens of possible boxes.
- Start from the trades. For any stretch, rebuild it at whatever bar size gives it enough bars to read, so a move of
  seconds and a move of hours look alike. Then the time frame never enters.
- First pass, from Jake's minimal-candle idea: condense stretches to their simplest form (one run, one pause) at every
  size, and find candidates cheaply.
- Second pass: zoom into each candidate and check the inside. Do the run and the pause match? Does the run have
  substance? Is the pause near the top?
- Teach the judgement from Jake's own boxed examples, at many lengths so the bar count means nothing. Synthetic
  stair steps can help get it started if they are built from real chunks of trades (real texture, made-up shape) and
  the joins are smoothed. Then run it on real data and let Jake answer yes or no to what it finds.
- Jake's existing projects, pattern_recognition2 and pattern_recognition3, already build boxes at many scales with
  readings such as efficiency and occupancy. The run-and-pause matching would be one of the later layers there.

## The studies

All on NQ, Friday 10 January 2025, Chicago time. Run `python studies/run_all.py` from the repository root to draw them
all again from `data/`.

| | Image | What it shows |
|---|---|---|
| 1 | `01_one_hour_1m.png` | One hour of 1-minute bars, 09:30 to 10:29. |
| 2 | `02_four_hours_1m.png` | Four hours of 1-minute bars, 09:30 to 13:29. |
| 3 | `03_four_hours_as_1_candle.png` | The four hours condensed into one candle: O 21922.50, H 22094.25, L 21802.75, C 22016.25. |
| 4 | `04_four_hours_as_2_candles.png` | Two candles: 09:30 to 11:29 down, 11:30 to 13:29 up. |
| 5 | `05_jake_drawing.jpg` | Jake's drawing on the 1-minute chart around 11:25 to 11:45: three loops. |
| 6 | `06_three_boxes_1m.png` | The three loops as boxes: small 1 (11:25 to 11:29), large (11:25 to 11:37), small 2 (11:38 to 11:41). |
| 7 | `07_under_one_minute.png` | The same from the trades: each small one at 5-second bars, the whole push at 10-second bars. |
| 8 | `08_runs_and_pauses_5s.png` | Small 1 at 5 seconds: run, mini pause, run, pause, three red, run, pause. |
| 9 | `09_one_larger_run_5s.png` | The same, read Jake's way: run, mini pause and run as one larger run, then everything to the right as its sideways. |
| 10 | `10_impulse_and_pause_1m.png` | Two boxes each, impulse and pause, for all three on the 1-minute chart. |

Measured on study 9 (5-second bars):

| | Range | Time |
|---|---|---|
| Run 1 | 24.0 pts | 35 s |
| Mini pause | 7.0 pts | 25 s |
| Run 2 | 23.0 pts | 35 s |
| One larger run | 41.2 pts | 95 s |
| Its sideways | 25.0 pts | 165 s |

Measured on study 10 (1-minute bars):

| | Impulse | Pause |
|---|---|---|
| Small 1 | 11:25 to 11:26, 36 pts, 2 bars | 11:27 to 11:29, 25 pts, 3 bars |
| Large | 11:25 to 11:30, 59 pts, 6 bars | 11:31 to 11:37, 23 pts, 7 bars |
| Small 2 | 11:38 to 11:39, 37 pts, 2 bars | 11:40 to 11:41, 16 pts, 2 bars |

## Data and its quirks

Both files are small cuts from pattern_recognition2.

- `data/nq_1m_2025-01-10_0930-1329.csv`: 1-minute bars, from `data/raw/NQ/NQ_1m.parquet` there.
- `data/nq_ticks_2025-01-10_1120-1145.csv`: every trade from 11:20 to 11:45, from
  `data/ticks/sample/nq_ticks_2025-01-05_to_2025-01-10.parquet` there.

Two corrections line them up, both in `studies/common.py`:

- The 1-minute file labels each bar with the minute it **closed**. The bar labelled 11:26 traded from 11:25 to 11:26.
  So every time on the 1-minute charts is a minute later than the trading it shows. The tick charts are shifted to
  match, so the two agree on screen.
- The two files are roll-adjusted differently. Tick prices sit 320.5 points below the 1-minute file, and the ticks are
  moved up by that amount. After both corrections, the ticks' own 1-minute bars match the file to the quarter point.

## Files

    README.md          this
    requirements.txt   pandas, matplotlib
    data/              the two data cuts
    studies/
      common.py        loading, condensing, drawing candles and boxes
      run_all.py       draws every image
    images/            the studies, plus Jake's drawing
