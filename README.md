# Can a sleep tracker tell when you're trying to sleep?

**Not on its own. It was off by about half an hour. I wrote a rule that gets within 5 minutes most nights.**

The whole project in 90 seconds, with sound:



https://github.com/user-attachments/assets/328864b3-70d9-4fb0-8a98-1a5e8ace05f1



I have a Withings sensor under my mattress. It knows when I get into bed, and it guesses when I fall asleep. I wanted the moment in between: when I put the movie away, closed my eyes and tried to sleep.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="figures/errors-dark.svg">
  <img alt="Average error over 11 nights and naps. Tracker's time in bed 38 minutes, tracker's sleep time 28 minutes, my rule 3.5 minutes." src="figures/errors-light.svg" width="100%">
</picture>

<sub>Error in the length of each sleep, over 11 nights and naps.</sub>

*By Arjun Srikanth, GP registrar (family medicine trainee) and mathematician. Built with Claude.*

## Why I did this

How long you take to fall asleep, and how much of the night you spend asleep, both depend on knowing when you started trying. Get that wrong and the other numbers are wrong too.

I watch movies in bed, so "in bed" can be almost two hours too early. The tracker's "asleep" time usually comes 10 to 40 minutes after I close my eyes.

## How it worked

1. **I wrote down the real times.** Each night, when I closed my eyes to sleep and when I got up. That was my answer key.
2. **I looked at the raw data.** Behind the app's summary, the sensor gives a movement score from 0 to 255 for every minute.
3. **I tried seven formulas** (A to G), kept the best one, and checked it on new nights.

## What I found

### 1. The answer was in the fidgeting

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="figures/night-dark.svg">
  <img alt="Movement each minute from 11pm to 1:30am. Constant small movements while watching a movie, then mostly still from about 12:35am. The tracker says in bed at 11:24pm and asleep at 1:05am." src="figures/night-light.svg" width="100%">
</picture>

<sub>One real night. Gaps are when I got out of bed.</sub>

Watching a movie means small movements all the time. Trying to sleep means lying mostly still, with a few big shifts. The change from one to the other is the moment I wanted, and the app's summary throws that detail away.

### 2. A simple rule finds it

Start from the first solid sleep (at least 10 minutes, so a short doze doesn't count). Slide a 10-minute window back. Keep going while at least 6 of the 10 minutes are still, meaning a movement score of 2 or less. Where that stops is when the trying started.

On the night above it says 12:34am. I'd written down 12:35am.

### 3. It came within 5 minutes on 13 of 15 sleeps

The average error was 3.8 minutes. Both misses (7 and 10 minutes) were nights I lay there restless after closing my eyes, so the rule thought I was still watching something.

A formula using only the app's summary numbers was off by about 14 minutes on average. The minute-by-minute data was what made the difference.

## What I'd take from this if I were building a sleep tracker

- **Ask what the number is for.** "In bed", "trying to sleep" and "asleep" are three different things.
- **Look at the raw data before adding a cleverer model.** The answer was already there, and the summary was hiding it.
- **Get a real answer key.** Two times written down each day was enough to show which formulas worked.

## How far you can trust it

- It's one person, one bed and one sensor. Someone who lies very still during a movie would break it.
- 9 of the 15 sleeps helped me build the rule. The other 6 were new, and 5 of those came within 5 minutes. That's the fairer number.
- I left out 5 sleeps: three nights and a nap from an unusual few days, and one nap the sensor didn't record.
- Naps are the weak spot. Lying still with a screen can look like one.

## Try it

It needs only Python, and comes with the night in the chart above:

```bash
python3 sleep_start.py example_night.csv
```

```
Started trying to sleep: 00:34
Tracker says asleep:     01:05
```

## Look closer

- [The rule, about 60 lines of Python](sleep_start.py)
- [The example night, minute by minute](example_night.csv)

<sub>Sensor: Withings Sleep Analyzer. My own project, not linked to Withings. Not medical advice.</sub>
