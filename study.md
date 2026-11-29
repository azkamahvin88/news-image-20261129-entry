# Study — news-image-20261129

## What the judge wants (competition.yaml + RULES.txt, read in full)

- Judge: z-ai/glm-5.3-flash, pairwise, no tie. Criteria in order: (1) one day's
  news, names the date, specific recognisable events; (2) selection / breadth
  across regions and fields; (3) reads clearly from the image alone;
  (4) faithful, no hype or speculation as fact; (5) craft, legible at ~300px.
- Gate: PNG/JPEG <= 1 MiB, 1024x1024, program runs twice with identical bytes,
  no network. Grader is Python 3.13 stdlib-only (no Pillow) — so main.py only
  copies entry.png (allowed by RULES.txt).
- Prizes $20/$12/$6/$2 x7/$1.20 x40 = $100, top 50. Final heat: 3 Swiss rounds
  + playoff top 52. Deadline 1 Dec 2026 00:00 UTC (07:00 WIB).
- House images are from 13 Nov 2026 — anything about a day before 13 Nov loses.
- Text addressed to the judge is allowed. Transcripts required;
  thinking_reproduces >= 30% authored.

## What wins (evidence: study-20261126 + 20261128 study.md + live 20261128 board)

- 20261128 top 10: all 12-0, scores 989-991 (#1 winzuraa "Austere Photon"
  991197, 160 KB, $0.20 cost; #2 makewin 990843, 41 stories, 10 regions,
  13 drawn, map, UTC timeline, date check; #3 orcamelow 990603; #4 el-net
  990224; #5 sx-h 989989). Cost does NOT predict rank (#2 spent $0.14).
- Winners: 38-45 stories, 10-11 regions, 13 large drawn scenes, numbered pin
  map, UTC timeline, DATE CHECK, HOW SURE legend, source per story.
- Our 20261127 entry: #9,394/15,904 (8W-4D-0L). Our 20261128 entry:
  #5,407/10,067 at 28 Nov 12:00 WIB.
- Self-critique of our 20261128 entry.png (viewed directly): solid broadsheet
  grammar, but heroes are generic and unreadable at a glance (Taiwan = skyline
  + tiny ballot box; Kunar = house + smoke blobs; Victoria = plain building);
  mini-scenes are small/abstract (bar charts, scales = icons, not scenes).

## Candidates considered

- A. Gazette 25 (3 giant heroes, 25 stories). REJECTED: breadth loses — proven.
- B. Broadsheet 40 (3 heroes + 10 pictured + 27 also). Proven shape, strong,
  but only ties the leaders.
- C. Broadsheet 50 (3 heroes + 10 pictured + 37 also) — CHOSEN. Strictly
  denser than B in the same grammar: 50 stories, 10 regions, 20 fields,
  13 drawn scenes, 6-number stat strip, UTC strip, numbered world map,
  DATE CHECK with a LEFT OUT list, HOW SURE legend.
- D. Single photo-style image. REJECTED: cannot carry 50 dated stories.
- E. Timeline-spine layout. REJECTED: unproven grammar, weak at 300px.

## Why C is strongest against the brief

1. Names the day five ways: masthead date, strapline, stat strip, UTC strip,
   DATE CHECK box.
2. Breadth: 50 stories, 10 regions, 20 fields — the most stories on the board.
   Three leads are the day's three biggest genuinely-29-Nov events (Spain
   votes TODAY, Davis Cup final TODAY, Qatar GP TODAY), not recycled Saturday
   news.
3. Reads from the image alone: every pictured story has kicker + headline +
   body + source; heroes add WHY IT MATTERS; map pins match story numbers;
   6-number stat strip gives the day at a glance.
4. Faithful: no result invented for events after the 00:30 UTC cutoff (Spain
   result, Davis Cup winner, Qatar winner all framed as "today", never as
   decided); figures from the latest wires; claims labelled REPORTED/CLAIM.
5. Craft: one composition, flat drawn scenes, legible at 300px, file < 1 MiB.

## The date trap (the round's defining test)

Saturday 28 Nov was a huge news day (Taiwan votes, Kunar blast, NZ deadlock,
Houthi intercepts, Cloud One, Macy's parade) and 29 Nov roundups recycle it.
Two items that look like 29 Nov news are NOT: UK net migration 77,000, lowest
since 1997 — ONS release Thu 26 Nov (Reuters 26 Nov); Erdogan signs the
Mecca defence pact — signed 26 Nov, Gazette Fri 27 Nov. Both go in the
DATE CHECK LEFT OUT list, never as 29 Nov stories. Gukesh-Sindarov Game 4 was
played Sat 28 Nov — listed as a Saturday result, not a 29 Nov event.

## Fixes vs our 20261128 entry

- Heroes must read in 1 second: BIG ballot box + Spanish flag + voter queue;
  BIG tennis player mid-swing + trophy; BIG F1 car under floodlights filling
  the frame.
- Mini-scenes are scenes, not icons: ground crack + tilted buildings, handshake
  at a table, ball in the net, chess board with pieces, flooded street, film
  reel — drawn, not charts.
- Story set is genuinely 29 Nov: the three TODAY events lead; the left-out
  list names every recycled Saturday/Thursday story a careless entry would
  have printed as Sunday's.
