# Task 5 Blind Hand-Check — FINAL TALLY (100/100 traces)

**Date:** 2026-12-29  
**Total:** `74 good_bed` | `10 unclear` | `14 no_echo` | `2 bad_pick`

## Page Summaries
- **Page 1/5:** 17 `good_bed`, 2 `unclear` (`#2, #10`), 1 `no_echo` (`#20`), 0 `bad_pick`
- **Page 2/5:** 16 `good_bed`, 1 `unclear` (`#21`), 3 `no_echo` (`#31, #34, #36`), 0 `bad_pick`
- **Page 3/5:** 11 `good_bed`, 4 `unclear` (`#43, #45, #49, #55`), 4 `no_echo` (`#47, #54, #57, #59`), 1 `bad_pick` (`#48`)
- **Page 4/5:** 18 `good_bed`, 1 `unclear` (`#80`), 1 `no_echo` (`#78`), 0 `bad_pick`
- **Page 5/5:** 12 `good_bed`, 2 `unclear` (`#87, #96`), 5 `no_echo` (`#84, #85, #88, #93, #94`), 1 `bad_pick` (`#82`)

## All Flagged Notes (1–100)
- **2** (`9.5MHz | inside`): unclear — noisier/speckled ~38 us; very faint fine line visible above the red-marked line, ambiguous which is the bed
- **4** (`50MHz | outside`): faint white line behind red pick
- **9** (`50MHz | inside`): faint/messy line, low contrast (confirmed `good_bed`)
- **10** (`50MHz | inside`): **IMPORTANT:** `upper_slanted_multilines` (3 parallel slanted lines above, opposite slope from bottom pick); marked `unclear` due to ambiguity over true bed return
- **14** (`50MHz | outside`): low contrast, faint/messy line (confirmed `good_bed`)
- **16** (`50MHz | inside`): `double_line` (2 white lines, red on upper/first line)
- **19** (`50MHz | inside`): `multi_line_stack` (~5 parallel lines, red on middle brightest)
- **20** (`50MHz | outside`): blurry, no visible bed
- **21** (`9.5MHz | inside`): unclear — very blurry/blotchy speckle, no clear bed
- **23** (`50MHz | outside`): faint but distinguishable white line behind red pick
- **24** (`50MHz | outside`): red pick on top brightest line; `subbed_band_~42.5us` (faint streak ~40 us, flat band ~42.5 us)
- **31** (`50MHz | inside`): no echo
- **33** (`9.5MHz | outside`): heavy salt-and-pepper speckle, brighter horizontal band behind red pick (confirmed `good_bed`)
- **34** (`50MHz | outside`): no echo
- **36** (`50MHz | inside`): no echo
- **39** (`50MHz | outside`): faint but distinguishable white line behind red pick
- **42** (`50MHz | outside`): faint white line behind red pick
- **43** (`50MHz | inside`): very very faint line, borderline (left `unclear`)
- **45** (`50MHz | outside`): unclear — super fine white line behind red pick, only ~1/4 of window length
- **46** (`50MHz | inside`): `faint_lower_parallel_band` (~39 us below main ~37.5 us bed)
- **47** (`9.5MHz | outside`): no echo
- **48** (`50MHz | inside`): **IMPORTANT:** `double_line_red_on_bottom` (2 sharp equally white lines ~0.9-1.0 us / ~76-84 m apart; red on lower). Marked `bad_pick` based on the first-returned continuous reflector rule from Lindzey et al. (2020, Sec. 3.3.1, citing Blankenship et al., 2001).
- **49** (`9.5MHz | inside`): unclear (speckled/messy)
- **52** (`50MHz | inside`): broad grey diffuse line on red pick (confirmed `good_bed`)
- **54** (`50MHz | outside`): no echo
- **55** (`50MHz | inside`): unclear
- **57** (`50MHz | inside`): no echo
- **59** (`50MHz | outside`): no echo
- **63** (`9.5MHz | inside`): confirmed `good_bed` (heavy speckle, continuous faint band along pick)
- **69** (`9.5MHz | inside`): confirmed `good_bed` (heavy speckle; faint line on left fades on right)
- **78** (`50MHz | outside`): no echo (bright gray haze; bright wedge bottom-left ~41-44 us)
- **80** (`9.5MHz | inside`): **IMPORTANT:** `abrupt_step_transition` across x=0 — faint thin line below pick on left (~37.5 us), thick bright band on right (~36.5 us); left `unclear`
- **82** (`9.5MHz | outside`): **IMPORTANT:** `bad_pick` — red pick (~32.0-32.5 us) sits ~2.0-2.5 us (~168-211 m) ABOVE clear continuous bed (~34.5 us at x=0); bright slanted wedge on right (off-nadir clutter/flank); at `GAP=2.0 us` noise window `n1` lands on the true bed
- **84** (`50MHz | outside`): no echo; `shallow_twtt_~17.5us` (y-axis 10-24 us)
- **85** (`50MHz | inside`): no echo
- **86** (`9.5MHz | inside`): confirmed `good_bed` (speckle; slightly patchy right of center)
- **87** (`50MHz | inside`): unclear — ~4 parallel lines (~36-41 us); red pick on brightest 3rd line (~38.5-39 us)
- **88** (`50MHz | inside`): no echo
- **92** (`9.5MHz | inside`): `broad_grey_band_above_pick` (~34-36 us above bright crisp ~36.5 us bed); kept `good_bed`
- **93** (`9.5MHz | outside`): no echo (pure speckle)
- **94** (`9.5MHz | outside`): no echo; `shallow_twtt_~16.5-17us` (y-axis 10-24 us), abrupt black cutoff ~22.5 us
- **96** (`9.5MHz | inside`): confirmed `unclear` (heavy speckle, faint broken band)
