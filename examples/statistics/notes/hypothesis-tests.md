---
title: Confidence intervals and hypothesis tests
subtitle: Deciding what a sample can tell us about everything we did not measure
lang: en
accent: "#8a5a2b"
max_pages: 7
---

A café says that its large coffee holds 350 ml. You buy one and measure it, and it holds 344 ml. That proves very little, because no machine fills two cups in exactly the same way. So you buy 25 cups, and their average is still 344 ml. Is the café giving people too little coffee, or were you unlucky with those 25 cups?

This whole topic answers that question. We will use these 25 cups from beginning to end.

## Sample and population

![A shelf with many cups on the left, 25 measured cups on a tray on the right](figures/sample.svg "We want to know about all the cups on the left, but we can only measure the tray on the right."){width=80%}

- The **population** is everything we want to know about. Here it is every large coffee this café makes.
- The **sample** is the part we really measured, which is 25 cups.
- A **parameter** is a number that describes the population. We almost never know it. The population mean is written $\mu$ (the Greek letter *mu*).
- A **statistic** is a number we calculate from the sample. The sample mean is written $\bar{x}$ (say "x bar"), and here $\bar{x} = 344$ ml.

One more statistic matters. The **standard deviation** of the sample, $s$, tells us how much single cups differ from each other. Here $s = 12$ ml, so a typical cup is about 12 ml above or below the average.

## The standard error: how much an average moves

If a friend buys another 25 cups, their average will not be exactly 344. It might be 346 or 341. The **standard error** (SE) tells us how much the average usually moves from one sample to the next:

$$SE = \frac{s}{\sqrt{n}} = \frac{12}{\sqrt{25}} = \frac{12}{5} = 2.4 \text{ ml}$$

![Three curves over millilitres: single cups spread widely, averages of 25 cups are close to the true mean](figures/spread.svg "Single cups are spread out, but averages of 25 cups stay close to the true mean.")

An average moves less than a single cup does, because in a group the fuller cups and the emptier cups partly cancel out. A larger $n$ (the number of things we measured) makes the standard error smaller. Because of the square root, you need four times as many cups to cut it in half.

These averages follow a bell-shaped curve around the true mean, even when single cups do not, as long as the sample is large enough. This fact is called the **central limit theorem**, and the usual rule of thumb for "large enough" is $n \ge 30$. With a smaller sample, such as our 25, the cups themselves should be roughly bell-shaped.

Many marks are lost by dividing by the wrong number. When a question is about an **average**, divide by $s/\sqrt{n}$. Use $s$ alone only when the question is about **one** cup.

## The confidence interval

Our best single guess for the true mean is 344 ml. A single guess like this is called a **point estimate**, and it is almost certainly a little wrong. A **confidence interval** is more honest, because it gives a range:

$$\bar{x} \pm t^{*} \cdot \frac{s}{\sqrt{n}}$$

The $t^{*}$ (say "t star") is the number of standard errors we go to each side. It comes from the t table, and you need two things to find it:

- **The confidence level.** 95% is the usual choice.
- **The degrees of freedom**, $df = n - 1$. For 25 cups, $df = 24$, and the table gives $t^{*} = 2.064$.

So the range is $344 \pm 2.064 \times 2.4$, which is $344 \pm 4.95$, or **from 339.0 ml to 349.0 ml**.

### What "95% confident" means

![Twenty horizontal lines, nineteen cross the true mean and one does not](figures/intervals.svg "Twenty people each measured 25 cups and made an interval. Nineteen caught the true mean, and one missed it.")

The 95% describes the **method**. If many people took their own sample and made an interval in this way, about 95 of every 100 intervals would contain the true mean. Nobody can see whether their own interval is one of the lucky ones.

In an answer, write: "We are 95% confident that the mean volume of a large coffee at this café is between 339.0 and 349.0 ml."

Lecture slide 6 says that there is a "95% probability that μ lies in the interval". Most textbooks count this as a mistake, because μ does not move. It is a fixed number, and once the interval is calculated, μ is either inside it or not. "95% confident" is the safe wording.

### What makes the interval wider or narrower

| Change | The interval becomes | Why |
|---|---|---|
| More cups (larger $n$) | narrower | the average moves less |
| Cups that differ more (larger $s$) | wider | every average is less certain |
| 99% confidence instead of 95% | wider | a longer interval misses the true mean less often |

## The idea of a hypothesis test

A test works like a fair trial. We begin by assuming that the café is honest, and we give up that idea only if the evidence would be very strange for an honest café.

- The **null hypothesis**, $H_0$, is the claim that nothing unusual is going on. Here $H_0: \mu = 350$.
- The **alternative hypothesis**, $H_1$, is what we would believe if $H_0$ fails. Here $H_1: \mu \ne 350$.

Both are about the population, so they use $\mu$ and never $\bar{x}$. We already know $\bar{x}$, so there is nothing to test about it.

Next we measure how far our sample is from the claim, counted in standard errors. This number is called the **test statistic**, and $\mu_0$ (say "mu nought") is the value in the claim:

$$t = \frac{\bar{x} - \mu_0}{s/\sqrt{n}} = \frac{344 - 350}{2.4} = -2.5$$

Our average is 2.5 standard errors **below** what the café promised. The minus sign only tells us the direction.

![A bell curve with both ends shaded, and our result inside the left shaded end](figures/curve.svg "If the café is right, 95% of samples land in the middle. Ours landed in the shaded end.")

If the café is right, a result this far from 350 is rare. We decide what "rare" means before we look at the data. This limit is called the **significance level**, $\alpha$ (*alpha*), and it is usually 0.05, or 5%. The 5% is shared between the two ends of the curve, and the edges are the same 2.064 we met above.

## A full answer, step by step

> *A café states that its large coffee contains 350 ml. A random sample of 25 cups has a mean of 344 ml and a standard deviation of 12 ml. Test at the 5% level whether the mean differs from 350 ml.*

1. **Hypotheses.** $H_0: \mu = 350$ and $H_1: \mu \ne 350$, where $\mu$ is the mean volume of all large coffees at this café.
2. **Conditions.** The sample is random, one cup does not affect another, and we assume that the volumes are roughly bell-shaped, because $n$ is below 30.
3. **Test statistic.** $t = \dfrac{344 - 350}{12/\sqrt{25}} = -2.5$ with $df = 24$.
4. **Decision.** The critical value is 2.064. Since $|-2.5| = 2.5$ is greater than 2.064, we reject $H_0$.
5. **Conclusion about the cups.** There is evidence at the 5% level that the mean volume is not 350 ml. The sample suggests that the café is putting in less.

Step 5 earns its own mark, so always end with the coffee, the batteries or the patients and not with $H_0$.

When the result is **not** in the shaded end, write "we do not reject $H_0$" and never "we accept $H_0$". A small sample may simply have been too weak to show the difference, just as a court that finds no proof has not shown that a person is innocent.

## The p-value

Software gives a **p-value** as well as $t$. It answers one question: *if the café were right, how often would a sample of 25 cups be at least this far from 350?* For our cups, $p = 0.02$, so it would happen about 2 times in 100.

- If $p < \alpha$, reject $H_0$. Here $0.02 < 0.05$, so we reject it.
- If $p \ge \alpha$, do not reject $H_0$.

The p-value is **not** the probability that $H_0$ is true. It starts by assuming that $H_0$ is true, so it cannot also tell us how likely that is. "The café has a 2% chance of being honest" is wrong. "An honest café would give a sample like this only 2% of the time" is right.

## The two ways to be wrong

![Four cases: the café is right or wrong, and we reject or do not reject](figures/errors.svg "The two red boxes are the two mistakes. We never know which box we are in."){width=82%}

- A **Type I error** is a false alarm, and its chance is $\alpha$. With $\alpha = 0.05$, we accuse 5 of every 100 honest cafés.
- A **Type II error** is a miss, and its chance is called $\beta$ (*beta*).
- The **power** of a test is the chance of noticing a difference that is really there, which is $1 - \beta$.

If you make $\alpha$ smaller, you accuse fewer honest cafés, but you also miss more bad ones. The way to improve both is to measure more cups.

## Choosing the right test

- **"Differs from", "has changed", "is not":** use a two-sided test with $H_1: \mu \ne \mu_0$. The 5% is shared between both ends.
- **"Less than", "at least", "has increased":** use a one-sided test with $H_1: \mu < \mu_0$ or $H_1: \mu > \mu_0$. The whole 5% sits at one end, so the critical value is smaller (1.711 for $df = 24$).

Choose the side from the words of the question, before you see the data. If you choose it after seeing that the average is low, you make a false alarm more likely.

### The interval gives the same answer

The 95% interval was 339.0 to 349.0, and 350 is outside it. For a two-sided test at 5%, this always means "reject $H_0$". If the claimed value is inside the interval, do not reject. This is a quick way to check your work.

### A real difference can still be a small one

With 10,000 cups, even a difference of 0.5 ml would be statistically significant, but nobody would notice half a millilitre of coffee. **Statistical significance** says that a difference is probably real. **Practical significance** asks whether it is large enough to matter.

## Four questions to try

1. A sample of 36 batteries lasts 51 hours on average, with $s = 6$. What is the standard error of the mean?
2. A 95% interval for a mean is 12.1 to 14.9. Would a two-sided test at 5% reject $H_0: \mu = 15$?
3. A test gives $p = 0.30$. A classmate writes, "So there is a 30% chance that $H_0$ is true." What should the sentence say?
4. A gym says that members lose **at least** 3 kg in the first month. You think that it is less. Write $H_0$ and $H_1$.

{.new-page}
## Answers

1. $SE = 6/\sqrt{36} = 1$ hour. If you wrote 6, you used the spread of single batteries and not of the average.
2. Yes, because 15 is outside the interval.
3. "If $H_0$ is true, a result at least this far from it would happen 30% of the time." This is not rare, so we do not reject $H_0$.
4. $H_0: \mu = 3$ and $H_1: \mu < 3$. What you suspect goes into $H_1$, and the equals sign always belongs to $H_0$.
