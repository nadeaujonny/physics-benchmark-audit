# Math23K: equation vs. answer screen

Source: Math23K as redistributed in github.com/ShichaoSun/math_seq2tree (`data/Math_23K.json`, 23,162 problems). Each problem stores an equation and an answer. All 22,903 equations that parse were evaluated and compared with the stored answer; 4 disagree, and all 4 are flawed:

- 12495: 987654321×123456789 − 987654320×123456788 is keyed 1111000000; the value is 1111111109 (= 987654321 + 123456788).
- 9718: (2·3·5·7·11·13·17·19)/(38·51·30·31) is keyed 1; the expression as written is 5.38 (a factor in the denominator was likely mistyped).
- 9761: the scores listed average 98.33, keyed 98 (one score group was likely mistyped; "100分" appears twice).
- 22085: the months are garbled ("5、10月份", divided by 10), keyed 21; the equation gives 8.7.

The answers are computed from the equations, so this screen cannot catch a wrong equation; it only shows that the stored answers are almost always consistent. Not reported (training-set data; no maintained upstream repo).
