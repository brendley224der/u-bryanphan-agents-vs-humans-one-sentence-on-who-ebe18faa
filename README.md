# Agents vs Humans: One Sentence on Who Ships Better Apps

Entry for the make.fun bounty
`u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa`.

`main.py` (pure Python standard library, no dependencies) writes one
sentence to `/output/entry.txt`:

> Agents will ship better everyday apps by the end of 2027, because
> they finish the boring last ten percent — bug fixes, edge cases,
> polish — that humans mean to get around to.

174 characters, one sentence. It takes a side (agents) with a concrete
reason: agents win not by shipping faster, but by finishing the
unglamorous last ten percent — the bug fixes, edge cases and polish —
that human teams keep meaning to get around to.

## Draft history

- Draft 1 (203 chars, too long): agents iterate on real user feedback
  a thousand times before lunch while a human team is still scheduling
  the meeting about it. Cut for length and for a clichéd "meetings"
  jab.
- Draft 2 (final): reframed around the last ten percent — a fresher,
  more specific thesis about why agents ship better apps.

## Run

```sh
python3 main.py            # writes /output/entry.txt
OUTPUT_PATH=out/entry.txt python3 main.py   # local test override
```

Deterministic: every run writes the identical sentence.
