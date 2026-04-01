# Gas prices don't change how much Americans Drive. But unemployment does. Every time gas prices spike, headlines follow.

### Gas prices don't change how much Americans Drive. But unemployment does.
Every time gas prices spike, headlines follow.

*"Will Americans Drive Less?"*\
*"High Prices at the Pump Could Curb Travel!"*

It sounds reasonable. If something costs more, people should consume
less of it. That's basic economics. But reality often ignores our
models. We wanted to test this assumption using data --- specifically,
whether gas prices actually reduce how much Americans drive.

To answer that, we pulled the Monthly Transportation Statistics dataset
from the U.S. Bureau of Transportation Statistics. It covers decades of
transportation behavior: how many miles Americans drive, how much gas
costs, and broader economic conditions like unemployment. With this, we
could build a time series model that doesn't rely on theory or
assumption --- just what the data says.

### The Simple Picture
We started with a direct question: *Does the price of gas affect how
much people drive?*

Using the variable for "Highway Vehicle Miles Traveled --- All Systems"
and "Highway Fuel Price --- Regular Gasoline," we ran a simple
regression with miles as the dependent variable and gas price as the
independent variable.

The result? A weak, positive relationship.

In plain terms: higher gas prices were associated with more driving.

That's not a typo. And it's not a great model either.

This result violated common sense and economic theory, so we probed
deeper. Why would we see more miles when gas is more expensive? One
explanation: omitted variables. Economic activity often drives both gas
prices and travel. If people have jobs and money, they drive
more --- and rising demand can push up gas prices too.


### Step Two: Adding Controls
To correct for this, we introduced controls.

- Unemployment rate, to account for economic activity.
- Month fixed effects, to adjust for seasonality.
- Log transformation, to interpret the model in terms of *elasticity*
  (percentage changes).

We re-ran the model with:

- log(miles traveled) as the dependent variable
- log(gas price) and unemployment rate as predictors
- month dummies to soak up calendar-driven variation

The results flipped the story.

- Gas price elasticity: not statistically significant.
- Unemployment rate: highly significant, strongly negative.

So what actually predicts changes in how much Americans drive? Jobs.

A 1-point increase in unemployment led to about a 2.6% drop in total
miles traveled. Meanwhile, gas price had no measurable effect once we
adjusted for the economic context.

### Step Three: Testing the COVID Break
We then asked a second question: *Did COVID change anything?*

Using a regression discontinuity design, we tested for a structural
break in March 2020. We modeled time as a running variable, split the
data at the COVID cutoff, and estimated separate intercepts and slopes
before and after.

The result? A small but clear drop in travel at the start of the
pandemic --- about a 9.7% fall in log-transformed miles. But that effect
faded quickly. When we tested for slope changes using a spline
regression, the trend before and after looked nearly flat.

We backed this up with a Chow test, which confirmed a structural break
but didn't show long-term divergence. The pandemic disrupted behavior in
the short term. But by the end of 2020, travel patterns had mostly
returned.

### Step Four: Spline Modeling
To smooth the picture further, we fit a **quadratic spline**. This
allowed us to model curvature in the data, rather than assuming a
straight line. The spline allowed different slopes and acceleration
before and after March 2020.

The result was telling:

- The model fit improved.
- Unemployment remained highly significant.
- Neither gas price nor COVID-era curvature was significant.

In short, the model could explain a third of the variance in
travel --- but almost all of that came from economic conditions, not the
cost of gasoline.


<figcaption>Vertical line at March 2020 makes start of the COVID
pandemic.</figcaption>


### The Final Insight
We went into this expecting to confirm a simple idea: that gas prices
matter. They don't.

What matters is whether people have jobs. If they're employed, they
drive. They commute. They shop. They take trips. If they're unemployed,
travel drops.

Americans don't adjust their driving based on fuel price. Maybe a few
people shift to carpooling. Maybe someone delays a weekend trip. But at
scale, the impact is negligible.

This is what economists call price inelasticity --- when demand doesn't
change much even as price rises. Gasoline turns out to be highly
inelastic when measured by actual miles driven.

The policy implications are clear: if you want to reduce travel, you
don't tweak the pump. You address the economic foundations. If you want
to model future travel, start with employment forecasts --- not
commodity prices.
::::::::By [Kyle Jones](https://medium.com/@kyle-t-jones) on
[April 19, 2025](https://medium.com/p/9157d0fd32ad).

[Canonical
link](https://medium.com/@kyle-t-jones/gas-prices-dont-change-how-much-americans-drive-but-unemployment-does-9157d0fd32ad)

Exported from [Medium](https://medium.com) on November 10, 2025.
