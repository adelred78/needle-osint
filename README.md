# Needle in a Haystack

**An open-source investigation (OSINT) where every statement leads back to its proof.**

A client notices strange things about her car: the tank empties too fast, the mileage climbs, the seat has moved, the radio is on another station. Someone else is driving it. Who, why, and who knows?

Two of us had to answer using only what was publicly visible online: no contact with anyone, no login to anyone's account, no guess presented as a fact.

> **This is a fictional case.** The client, her family, the neighbour and all their accounts were created by EPITECH for a second-year cybersecurity project. No real person is accused of anything.

![Map of the investigation: accounts, how each one was found, hypotheses and conclusion](mindmap/mindmap.png)

*The full map ([zoomable SVG](mindmap/mindmap.svg)). Solid line: link documented by a source. Dotted line: link we deduced. J = log entry, P = capture.*

## In numbers

| | |
|---|---|
| Log entries | 113, each with its source, date and reliability |
| Captures | 111, numbered and hashed with SHA-256 |
| Hypotheses | 6 at the start, compared until the end, 1 ruled out |
| Decoy accounts ruled out | 5, with the criteria written down |
| Platforms cross-checked | Mastodon, Bluesky, Facebook, Instagram, LinkedIn, GitHub, Geneanet, a blog, an online CV |

## Where to start

The documents are in French, the language of the defense.

| Document | What it is for |
|---|---|
| [report/report.md](report/report.md) | The full report: summary, method, analysis, answer to the client, limits |
| [mindmap/](mindmap/mindmap.md) | The map, and how to go from a link to its source |
| [notes/journal.md](notes/journal.md) | The log: one line per finding, including the dead ends |
| [notes/plan.md](notes/plan.md) | Questions, starting hypotheses, and how they evolved |
| [notes/exclusions.md](notes/exclusions.md) | What we collected and then decided not to use, and why |
| [evidence/index.md](evidence/index.md) | The 111 captures with their source and hash |

## How to follow a claim

Take this sentence from the report: a post describes a night drive two days after a planned car sale. It ends with `[J97 ; P066]`.

1. **J97** in the log gives the account, the address of the post, and how we found it.
2. **P066** in the index gives the capture and its SHA-256 hash.
3. The section on limits says what it does **not** prove: nobody identified the driver.

## What we concluded

The most likely scenario is shared use of the car, with the son as the presumed main user. The report keeps the word *presumed* everywhere: a car of the same model and colour is a clue, not an identification. It also lists what would settle the question, such as a distinctive mark on the car or two weeks of mileage readings.

## Check the case file yourself

A report with 1,600 references breaks easily: a renamed file or a wrong number is enough. This small script (standard library only) checks every hash, every reference and every link:

```bash
python3 scripts/verify_evidence.py
```

![The script passes, one character is added to a capture, and it reports it](docs/verify.gif)

Its tests change one byte in a capture, delete a file or quote an entry that does not exist, and make sure it notices:

```bash
python3 -m unittest discover test
```

The script and its tests were written after the project, for this public version. A hash shows that a file has not changed since it was indexed. It does not show that its content is true.

## Who did what

**Adel Redjemi** ([@adelred78](https://github.com/adelred78)): structure of the case file, plan and first hypotheses, 69 of the 113 log entries (family tree, husband, brother and son's accounts, dating of the decoy accounts), report and detailed map.

**Abdelkader Ait Benamara** ([@aitbenamaraabdelkader27](https://github.com/aitbenamaraabdelkader27)): 44 log entries (neighbour, sister, code repository, vehicle comparisons), consolidation and review of the evidence.

An AI assistant helped us consolidate part of the log. Where that happened, the log says so.

## About this public version

- The history of the working repository is not included.
- Twelve captures were masked or marked. Some showed real people: faces in a room, names, mutual connections. Two imitate official documents and now carry the word FICTIF.
- The address of the file share used in the scenario is not given.
- Some accounts may disappear. The captures are there for that reason.

EPITECH Paris, November and December 2026.
