# Can a sleep tracker tell when you're trying to sleep?

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="figures/banner-dark.svg">
  <img alt="Average error over 11 nights and naps. The tracker was 28 minutes off. My rule was 3.5 minutes off. Each dot is a minute." src="figures/banner-light.svg" width="100%">
</picture>

**Not on its own. It was off by about half an hour. I wrote a rule that gets within 5 minutes most nights.**

The whole project in 90 seconds, with sound:

https://github.com/user-attachments/assets/328864b3-70d9-4fb0-8a98-1a5e8ace05f1

*By Arjun Srikanth, GP registrar (family medicine trainee) and mathematician. Built with Claude.*

## The moment it misses

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="figures/moments-dark.svg">
  <img alt="Three moments on one real night. In bed at 11:24pm, watching a movie. Trying to sleep at 12:35am, the moment I wanted. Asleep at 1:05am, which is what the tracker said." src="figures/moments-light.svg" width="100%">
</picture>

I have a Withings sensor under my mattress. It knows when I get into bed, and it guesses when I fall asleep. I wanted the moment in between, when I put the movie away and closed my eyes.

It matters because how long you take to fall asleep, and how much of the night you spend asleep, are both counted from there.

## What I found

### 1. The answer was in the fidgeting

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="figures/night-dark.svg">
  <img alt="Movement each minute from 11pm to 1:30am. Constant small movements while watching a movie, then mostly still from about 12:35am. The tracker says in bed at 11:24pm and asleep at 1:05am." src="figures/night-light.svg" width="100%">
</picture>

Behind the app's summary, the sensor scores my movement every minute. Watching a movie means small movements all the time. Trying to sleep means lying mostly still. The app's summary throws that detail away.

### 2. A simple rule finds the moment

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="figures/rule-dark.svg">
  <img alt="The rule walks backwards through the night from solid sleep at 1:05am. A 10-minute window slides back while at least 6 of the 10 minutes are still. It stops at 12:34am." src="figures/rule-light.svg" width="100%">
</picture>

I tried seven formulas and kept the best one. On this night it says 12:34am. I'd written down 12:35am.

### 3. It works on new nights too

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="figures/nights-dark.svg">
  <img alt="Sleeps it got to within 5 minutes: 8 of the 9 I built it on, and 5 of 6 new ones." src="figures/nights-light.svg" width="100%">
</picture>

Both misses (7 and 10 minutes) were nights I lay there restless after closing my eyes, so the rule thought I was still watching something.

## If I were building a sleep tracker

> [!TIP]
> - **Ask what the number is for.** "In bed", "trying to sleep" and "asleep" are three different things.
> - **Look at the raw data before adding a cleverer model.** The answer was already there, and the summary was hiding it.
> - **Get a real answer key.** Two times written down each day was enough to show which formulas worked.

## How far you can trust it

- It's one person, one bed and one sensor. Someone who lies very still during a movie would break it.
- The 6 new sleeps are the fairer test, because the other 9 helped me build the rule.
- I left out 5 sleeps: three nights and a nap from an unusual few days, and one nap the sensor didn't record.
- Naps are the weak spot. Lying still with a screen can look like one.

<details>
<summary><b>The numbers in detail</b></summary>

- The errors at the top are for the length of each sleep, over 11 nights and naps. The tracker's time in bed was off by 38 minutes, its sleep time by 28, and my rule by 3.5.
- For the moment I started trying to sleep, the average error over 15 sleeps was 3.8 minutes. A formula using only the app's summary numbers was off by about 14.
- The rule: start from the first solid sleep of at least 10 minutes. Slide a 10-minute window back while at least 6 of the 10 minutes are still, meaning a movement score of 2 or less out of 255.

</details>

<details>
<summary><b>Try it yourself</b></summary>

It needs only Python, and comes with the night in the pictures above:

```bash
python3 sleep_start.py example_night.csv
```

```
Started trying to sleep: 00:34
Tracker says asleep:     01:05
```

</details>

## Look closer

- [The rule, about 60 lines of Python](sleep_start.py)
- [The example night, minute by minute](example_night.csv)

<sub>Sensor: Withings Sleep Analyzer. My own project, not linked to Withings. Not medical advice.</sub>
