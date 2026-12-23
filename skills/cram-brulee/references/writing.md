# How to explain, and how it should sound

Contents: [Explain names and terms](#explain-every-name-and-term-where-it-appears) · [Finish the connection](#finish-the-connection) · [Say the exact thing](#say-the-exact-thing) · [The sound](#the-sound) · [Points or paragraphs](#points-or-paragraphs) · [Headings](#headings) · [Cutting](#cutting-without-losing-anything) · [Other languages](#other-languages)

## Explain every name and term where it appears

For each name, place, date, event, term, symbol, abbreviation or foreign word, ask whether this reader would know it. If they might not:

- A few words are enough: put them in parentheses straight after it. *The haematocrit (the share of the blood that is red cells) rises.*
- It needs more than about fifteen words: stop and explain it in its own sentence or two **before** you use it. A long explanation inside parentheses breaks the sentence.
- Say what it is, and then why it matters here.
- Give the idea first and its name second, because a name is easier to keep once there is something to attach it to. Do give the name, since the exam will use it.
- Never explain one hard word with another.
- Explain at the first use in each file. If it comes back many pages later, remind in three or four words.
- Introduce a person when they first act: who they are, and what they have to do with this topic.

`python scripts/lint.py notes.md --first-mentions` lists each name and bold term with the sentence that introduces it, which makes the gaps easy to see.

## Finish the connection

When two things are linked, give both sides and the reason. "This is similar to osmosis" leaves the work to the reader. "Osmosis moves water, and diffusion moves the dissolved substance, but both go from where there is more to where there is less" does the work.

- An example is finished when it says who, does what, to whom, with what result, and which idea it shows.
- A quotation is finished when the reader knows who speaks, in what situation, and what the words do.
- A number is finished when the reader knows what it is compared with. Keep the few numbers that carry the point, and leave the rest out.
- A study is easier to keep as a tiny story (who wondered what, what they did, what surprised them) than as a row of facts.

One or two recurring people or objects can carry the examples through a whole file. The reader then learns the situation once and spends their attention on the idea.

## Say the exact thing

The reader takes every word literally, more so in a second language.

- "Think of a family plan" → "Think of a phone contract that a whole family shares, where one bill covers five numbers."
- "This can affect results" → "This makes the average look higher than it is."
- Every *it*, *this* and *they* points to one clear thing. Repeat the noun when there is any doubt.
- Use the same word for the same idea from beginning to end. A synonym looks like a new idea.
- Avoid idioms. Compare only with things the reader has met, and explain both sides of the comparison.
- If the experts disagree, or nobody knows, say that plainly and give both sides.

## The sound

Write as a good teacher talks to one interested student: full sentences, everyday words, calm, and clear about why one thing leads to another. *Because, so, although, which means* and *while* do most of the work.

Take one idea, why the stock market fell so fast in 1929, and four ways to write it.

**Packed.** "Margin calls following the October crash triggered a self-reinforcing deflationary liquidation." Correct, and useful only to someone who already knows it.

**Like an advert.** "One bad day. Thousands of margin calls. And nothing was ever the same." The rhythm is doing the work that the explanation should do.

**Fragmented.** "Prices fell in October 1929. Many people had bought on margin. Brokers wanted money. Prices fell more." Every fact is there, and nothing connects them.

**Explained.** This is the one to aim for:

> In the 1920s many Americans bought shares *on margin*, which means that they paid a small part of the price themselves and borrowed the rest from their broker. This worked while prices were rising. When prices fell in October 1929, many shares were suddenly worth less than the loan behind them, so the brokers asked for their money back at once (a *margin call*). To pay, people had to sell their shares, and because so many were selling at the same moment, prices fell again and more loans were called in.

It is the longest of the four and the quickest to understand.

Habits that make a text sound machine-made:

- "not X, but Y" again and again, groups of three for rhythm, questions the text answers itself, a clever last line for every paragraph, long dashes everywhere
- labels such as "In simple words" or "Key takeaway", which also talk down to the reader
- *delve, crucial, pivotal, tapestry, testament, unlock*, and "plays an important role"
- praise for the topic or its author
- the same shape in every section, for instance a "Significance" line each time
- many sentences built alike, such as a statement followed by "because"

Do not swing to the other side and write dull textbook prose. A concrete, slightly surprising example does more for a tired reader than any clever phrase.

## Points or paragraphs

The most common complaint about explained notes is the long paragraph that tries to say four things at once. Before you keep a paragraph, count its ideas.

- **Separate ideas** (causes, types, steps, criticisms, conditions): points, one idea each, one or two full sentences. Put the term in bold at the start when there is one.
- **One idea that unfolds** (a story, a scene, a chain of causes, an argument): a paragraph of three to five sentences. Points would break the "because".
- **Things to compare along the same lines**: a table with short cells.
- Never use points that are only keywords. If a point would mean nothing to someone who missed the lecture, it is not finished.

## Headings

A heading tells the reader what is in the section, so that they find it from the contents list the night before. "Three problems with the theory" and "How the kidney saves water" work. "The great escape" and "Looking closer" do not. No slogans, no exclamation marks.

## Cutting without losing anything

Length comes from repetition far more often than from content. Cut in this order:

1. text that says what the picture or table beside it already shows, leaving one sentence to connect them
2. the same study, example or definition explained in full in two places
3. a second and third example that show nothing new
4. sentences that announce ("This section will look at…") or close ("This shows how important…")
5. empty space from forced page breaks

Stop when the next cut would make an idea harder to understand or an exam question harder to answer.

## Other languages

Write in the language of the exam and keep the course's own terms in it. If the reader's first language is different and they want help, put the meaning of a hard word in that language beside it, once. For right-to-left languages set `lang` in the front matter and see [layout.md](layout.md). The lists of tired phrases above are English, but every language has its own: read the text aloud and cut whatever sounds like a brochure.
