# BIG-Bench-Hard (BBH): independent re-check

Repo: [suzgunmirac/BIG-Bench-Hard](https://github.com/suzgunmirac/BIG-Bench-Hard) at commit 9ee07bd. Checked 2026-12-06.

The key problems we found were already reported in [#20](https://github.com/suzgunmirac/BIG-Bench-Hard/issues/20) (by h-a-forster). We reproduced them from scratch with our own parsers and posted the confirmation [as a comment there](https://github.com/suzgunmirac/BIG-Bench-Hard/issues/20). We are not opening a duplicate issue.

## Confirmed problems (already in #20)

**geometric_shapes: 50 of 250.**
- 25 paths that draw a rectangle are keyed "trapezoid".
- 25 paths that draw a circle are keyed "ellipse".
- "rectangle" and "circle" are also among the options on these items.
- BIG-bench's task.json scores both names as correct, so the error came in when BBH converted the task to one target per item.

**date_understanding: 20 of 250.** On 13 of these, no option is correct.
- The three bad premises below are wrong in every item that uses them.
  - "5-year anniversary" of Jan 2, 1958: the keys assume 1961; it should be 1963.
  - "Thanksgiving of 2001": the keys use 2002 dates; it should be 11/22/2001.
  - "2015 is coming in 36 hours": the keys assume Dec 29; it should be Dec 30, 2014.
- Item 74 ("one week from today", Jan 31 2012) is keyed 02/06; it should be 02/07.
- The errors come from BIG-bench itself, where the same premises give 28 wrong items out of 369.

Method: group the items by premise. Work back from each key to the "today" it implies. Then check each premise's "today" by hand (41 premises).

## Minor notes (added in our comment)

- Eggs premise (items 7, 31, 84, 89, 97, 106, 173, 213): "today" is ambiguous between 06/17 and 06/18/2017, depending on whether she eats the first egg on May 9 or on May 10.
- Items 4, 16, 32, 51, 155, 215 say "Tue, 7/9/1972", but 7/9/1972 was a Sunday. The answers don't depend on the weekday.

## Checked with no mismatches

All of these were checked with deterministic solvers (no eval):
- boolean_expressions (250)
- multistep_arithmetic_two (250)
- word_sorting (250)
- dyck_languages (250)
- navigate (250)
- web_of_lies (250)
- object_counting (250)
- tracking_shuffled_objects: three, five and seven objects (750)
- logical_deduction: three, five and seven objects (750). Brute force over permutations found exactly one solution per item, and it matched the key.
- penguins_in_a_table (146): 114 solved by code, 32 by hand.

Item numbers are 1-based, the same convention as #20.
