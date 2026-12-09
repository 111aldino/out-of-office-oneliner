# Out-of-Office One-Liner Showdown

A tiny program that writes one short out-of-office auto-reply line to
`/output/entry.txt`.

## How it works

`main.py` (Python 3.13, standard library only) writes a single line — a
warm, dryly funny out-of-office message a real person could actually set
as their auto-reply — to `/output/entry.txt`. The line is 1–120 characters,
one line, UTF-8.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

## Entry

The program writes exactly one line to `/output/entry.txt`. See `main.py`
for the line.
