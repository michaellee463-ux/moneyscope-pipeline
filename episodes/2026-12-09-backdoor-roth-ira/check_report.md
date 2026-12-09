# Independent fact-check (step B): MoneyScope long-form "Backdoor Roth IRA 2026 & 2027"

Checked 2026-12-09, about 18:00 ET, for posting Thu 2026-12-10 16:00 ET. The checker had not seen the build. It did its own primary-source research first and read `research.md` and `qc.md` only afterwards. Nothing was posted, edited or committed.

## VERDICT: PASS

**Required fixes: none.** Every number, rule, quote and date in the narration, on screen, in the thumbnail, the description, the tags, the TikTok caption and the pinned comment matches a primary source (or a published report of the 2018 remark), and the Python math matches. The suggestions further down are optional.

---

## 1. Primary sources opened in this check

Note on access: `curl` to irs.gov, govinfo.gov, law.cornell.edu and docs.house.gov is blocked by the cloud proxy (HTTP 403), so pages were read with WebFetch. WebFetch's stored copies stop at 120,000 characters. That keeps page 289 of House Report 115-466 out of reach, so footnotes 268 and 269 were read in three published reproductions instead (see 1c).

### 1a. Limits (IRS news releases; both exist)
| Claim (where) | IRS text | Result |
|---|---|---|
| 2026 Roth phase-out, single/HoH, $153,000 to $168,000 (0:23–0:36, chart 0:30–0:45, description, TikTok) | IR-2025-111, **Nov. 13, 2025**: "between $153,000 and $168,000 for singles and heads of household" | OK |
| 2026, MFJ $242,000 to $252,000 (0:36–0:43, chart, description, TikTok) | IR-2025-111: "between $242,000 and $252,000" | OK |
| MFS $0 to $10,000 (description only) | IR-2025-111 / IR-2026-136: "not subject to an annual cost-of-living adjustment and remains between $0 and $10,000" | OK |
| 2027: $158,000 to $173,000 single/HoH; $250,000 to $260,000 MFJ (0:43–0:51 "cutoffs … $173,000 and $260,000", chart 0:46–1:02, description) | IR-2026-136, **Nov. 12, 2026**: "between $158,000 and $173,000 for singles and heads of household"; MFJ "between $250,000 and $260,000". The IRS GovDelivery bulletin for IR-2026-136 gives the same figures. | OK |
| IRA limit $7,500 for 2026 and 2027; $8,600 at 50+ (1:51–2:01, description) | IR-2025-111: limit "increased to $7,500 from $7,000"; catch-up "increased to $1,100". IR-2026-136: "remains $7,500"; catch-up "remains $1,100". Python: 7,500 + 1,100 = 8,600 for both years. | OK |
| 24% as an example federal rate | IR-2025-103 (Oct. 9, 2025): 2026 brackets include 24% (single over $105,700; MFJ over $211,400). Labelled "example" on screen. | OK |
| Roth 401(k) has no income limit (0:51–1:02, description) | IRS Roth comparison chart: "No income limitation to participate." | OK |
| Deadline for 2026 contributions: April 15, 2027 (description) | 2026 Form 8606 line 1 ("…from January 1, 2027, through April 15, 2027"); 2026 draft Instructions for Form 8606 (dated Sep 21, 2026). April 15, 2027 is a Thursday (Python). | OK |

URLs: https://www.irs.gov/newsroom/401k-limit-increases-to-24500-for-2026-ira-limit-increases-to-7500 · https://www.irs.gov/newsroom/401k-limit-increases-to-25500-for-2027-ira-limit-remains-7500 · https://content.govdelivery.com/accounts/USIRS/bulletins/4328e49 · https://www.irs.gov/newsroom/irs-releases-tax-inflation-adjustments-for-tax-year-2026-including-amendments-from-the-one-big-beautiful-bill · https://www.irs.gov/retirement-plans/roth-comparison-chart

### 1b. Law and forms
| Claim | Source | Result |
|---|---|---|
| All traditional, SEP and SIMPLE IRAs are one pot, valued at year end (2:35–3:44) | IRC 408(d)(2): "(A) all individual retirement plans shall be treated as 1 contract … (C) … computed as of the close of the calendar year". 2026 Form 8606: "'traditional IRA' includes traditional SEP IRAs and traditional SIMPLE IRAs". | OK |
| Roth IRAs are not in the pot (description) | IRC 408A(d)(4)(A): "Section 408(d)(2) shall be applied separately with respect to Roth IRAs and other individual retirement plans." | OK |
| A spouse's IRAs are not in the pot; each spouse files their own 8606 (3:39–3:44) | 408(d)(2) applies per individual; Form 8606 instructions require a separate form for each spouse | OK |
| Line 6 is the Dec 31 value (on-screen form card at 2:10–2:19, 3:27–3:38 tag, description, TikTok) | 2026 Form 8606 (tax year 2026, not marked draft): line 6 "Enter the value of all your traditional IRAs as of December 31, 2026, plus any outstanding rollovers." Line 1 is nondeductible contributions, line 8 the net amount converted, line 18 "Taxable amount". The card's paraphrases are correct. | OK |
| Only pre-tax dollars can be rolled into a workplace plan (3:44–3:57) | IRC 408(d)(3)(A)(ii): the amount paid into the plan "may not exceed the portion … which is includible in gross income" | OK |
| A plan does not have to accept the roll-in | IRS rollovers page: "Your retirement plan is not required to accept rollover contributions." | OK |
| No income limit on conversions since 2010 (1:19–1:26) | IRC 408A notes: Pub. L. 109-222 §512(a)(1) "struck out former subpar. (B)" (the $100,000 AGI limit), effective "taxable years beginning after December 31, 2009" | OK |
| A conversion can't be undone; that ended in 2018 (3:57–4:04) | IRC 408A(d)(6)(B)(iii), added by Pub. L. 115-97 §13611, effective "taxable years beginning after December 31, 2017". IRS IRA FAQs: "A Roth IRA conversion made on or after January 1, 2018, cannot be recharacterized." Pub 590-A (2025): "No recharacterizations of conversions made in 2018 or later." | OK |
| Each conversion has its own 5-year clock; 10% on the taxable part before 59½ (4:04–4:16) | IRC 408A(d)(3)(F): a distribution allocable to a conversion "within the 5-taxable year period beginning with the taxable year in which such contribution was made", then "section 72(t) shall be applied as if such portion were includible in gross income", limited to the part that was included in income | OK |
| Earnings are generally tax-free only after 5 years and 59½ (4:16–4:22; description adds death, disability, first home) | IRC 408A(d)(2): 59½ / death / disability / first home, and not "within the 5-taxable year period beginning with the first taxable year for which the individual made a contribution" | OK |
| $50 penalty for skipping Form 8606 (2:08–2:19, description) | Instructions for Form 8606 (2025 and 2026 draft): "you must pay a $50 penalty, unless you can show reasonable cause." | OK |
| Anyone with earned income can contribute to a traditional IRA at any income level (1:08–1:19) | Pub 590-A (2025): contributions need "taxable compensation"; "There is no upper limit on how much you can earn and still contribute"; the age-70½ cutoff "has been repealed" for years after 2019 (SECURE Act). | OK |
| "High earners with a retirement plan at work just can't deduct it" (1:13–1:19, on-screen Rule 1 card) | True as stated. In 2026 a covered single filer's deduction phases out at $81,000–$91,000 and a covered MFJ filer's at $129,000–$149,000 (2027: $83,000–$93,000 and $133,000–$153,000), all below the Roth cutoffs. It leaves something out: a high earner with no plan whose **spouse** has one also can't deduct (2026 MFJ $242,000–$252,000; 2027 $250,000–$260,000; IR-2025-111 / IR-2026-136; Pub 590-A: "if you or your spouse was covered"). Nothing false is said, and step 1 ("take no deduction") is right either way. See optional suggestion 1. | OK |

URLs: https://www.law.cornell.edu/uscode/text/26/408 · https://www.law.cornell.edu/uscode/text/26/408A · https://www.irs.gov/pub/irs-pdf/f8606.pdf · https://www.irs.gov/pub/irs-pdf/i8606.pdf · https://www.irs.gov/pub/irs-dft/i8606--dft.pdf · https://www.irs.gov/retirement-plans/retirement-plans-faqs-regarding-iras · https://www.irs.gov/publications/p590a · https://www.irs.gov/pub/irs-pdf/p590b.pdf (exists, 2025 edition) · https://www.irs.gov/retirement-plans/plan-participant-employee/rollovers-of-retirement-plan-and-ira-distributions

### 1c. "Why it's legal" (1:02–1:44)
- **House Report 115-466 (1:28–1:38).** The report is the conference report on H.R. 1, Tax Cuts and Jobs Act, ordered printed Dec. 15, 2017 (govinfo, opened; the fetch stops before page 289). Footnote text as reproduced by mymoneyblog (which gives footnote numbers 268 and 269), a Kitces reader comment (268 and 269) and NAPA Net (2019, "see page 289"): "Although an individual with AGI exceeding certain limits is not permitted to make a contribution directly to a Roth IRA, the individual can make a contribution to a traditional IRA and convert the traditional IRA to a Roth IRA" (268 adds ", as discussed below."). The on-screen quote "…the individual can make a contribution to a traditional IRA and convert the traditional IRA to a Roth IRA." matches footnote 269 word for word, and the ellipsis marks the part left out. The narration's paraphrase ("a person over the income limit can contribute to a traditional IRA, and convert it to a Roth") is faithful.
  - **"Congress put it in writing": fair.** The sentence is in the conference committee's joint explanatory statement, printed as a House report. The narration names "the conference report", and the card names House Report 115-466. Nothing calls it statute.
- **2018 IRS remark (1:38–1:44).** The quote "it's allowed under the law" is from the full sentence "But in this one that we're talking about, it's allowed under the law." Donald Kieffer Jr., IRS TE/GE tax law specialist, said it on Tax Talk Today. Tax Notes Today reported it July 11, 2018, as did Ed Slott in Financial Advisor magazine on the same day ("said July 10 on a Tax Talk Today webcast, reported by Tax Notes") and NAPA Net ("a July 10, 2018, Tax Talk Today").
  - **Date July 10, 2018: confirmed.** One blog (Zollars) prints "June 10", but June 10, 2018 was a Sunday (Python), so that is a slip there.
  - **Labelled informal: yes.** "INFORMAL REMARKS, NOT FORMAL IRS GUIDANCE" is on the card from 1:40.0 to 1:44.4, before and during the quote. The description says the remark "was informal, not formal guidance".
  - The official also gave a general step-transaction caution (NAPA). Leaving it out does not misrepresent his conclusion.

URLs: https://www.govinfo.gov/content/pkg/CRPT-115hrpt466/html/CRPT-115hrpt466.htm · https://www.mymoneyblog.com/backdoor-roth-ira-now-official.html · https://www.napa-net.org/news/2019/7/case-week-de-villainizing-backdoor-roth-iras/ · https://fa-mag.com/news/irs-finally-says-back-door-roth-s-are-ok-39697.html · https://www.currentfederaltaxdevelopments.com/blog/2018/7/12/irs-indicates-agency-accepts-back-door-roth-ira-contribution-technique

## 2. Math (Python, exact fractions, Form 8606 lines 5–11)
```
50+ limit 2026: 8600  2027: 8600
pot 75000 ratio 1/10 tax-free 750 taxable 6750 taxable share 0.9
tax at 24%: 1620
pretax 0 -> 0% · 7,500 -> 50% · 30,000 -> 80% · 67,500 -> 90% · 142,500 -> 95%  (taxable share of a $7,500 conversion with $7,500 basis)
taxed share of pot: 1/10
```
Every number matches the narration, the screen (2:45–3:27) and the description. The assumption of no growth and no other withdrawals is labelled on screen and in the description.

Charts were checked in code from pixels:
- Income bars: the 2026 chart is 5.405 px per $1,000 at all four boundaries ($153k, $168k, $242k, $252k), and the 2027 chart is 5.473 px per $1,000 at $158k, $173k, $250k and $260k. They are drawn to scale, and the gold range starts where the green bar ends.
- Pot bar: the yellow (after-tax) share is about 10%.
- Conversion bar: labelled "shown 10x larger".

## 3. Video, thumbnail and chapters
- ffprobe: h264 1920x1080, 30 fps, AAC 48 kHz stereo, **297.68 s (4:57.7)**, within 3–6 min. Thumbnail is a 1280x720 JPEG.
- Audio: −16.0 LUFS integrated. Narration ends 294.88 s; music runs until ~297.0 s, then silence to the end. Nothing is cut off.
- Frames reviewed:
  - full resolution every 5 s, plus 0, 1, every chapter time, 86.6, 87.5, 98.5, 101, 102.5, 104.2, 151.5, 152.5, 222, 223.8, 236.3, 237.5 and 297.5 s;
  - contact sheets every 2 s across the whole video;
  - full-resolution crops of the small source lines and the Form 8606 and 3-rules cards.

  No wrong numbers, no typos, no cut-off text. The only overlap is the normal cross-fade at 3:44.5. Every data scene has a source line and every example scene has "EXAMPLE". Count-up animations briefly show intermediate values (e.g. $88,453 at 0:30, $241,999 at 0:40, $7,493 at 1:52, 48% and 61% at 3:20) that settle on the correct values; this is normal "numbers building".
- Frame 0 / 1.0 s: "BACKDOOR ROTH IRA / TAX-FREE, OR 90% TAXABLE? [EXAMPLE]". The hook number is labelled as an example from frame 0, and "IN OUR EXAMPLE" appears again at 0:08.
- Chapters: the description's 0:00 / 0:14 / 1:02 / 1:44 / 2:30 / 3:44 / 3:57 / 4:22 were measured against the on-screen chapter label. It switches at 15.0, 62.4, 104.9, 150.4, 224.5, 237.9 and 262.5 s, each within 1 s after the listed time. YouTube rules are met: starts at 0:00, 8 chapters, each at least 10 s (the shortest is 13 s), ascending.
- Thumbnail: "IRS RULES · 2026 & 2027 / BACKDOOR ROTH IRA / THE DEC 31 TAX TRAP / Who needs it · the 3 steps · the pro-rata rule". It is honest: the video delivers each item, and there is no unlabelled number.

## 4. Pronunciation (script.md phonemes)
| Term | Phonemes | Verdict |
|---|---|---|
| Roth | ɹˈɑːθ ("rawth") | OK |
| pro-rata, respelled "pro rate a" | pɹˈoʊ ɹˈeɪt ɐ ("pro-RAY-tuh") | OK |
| SEP | sˈɛp ("sep", the common spoken form) | OK |
| SIMPLE | sˈɪmpəl | OK |
| 8606 | ˈeɪɾisˈɪks ˈoʊ sˈɪks ("eighty-six oh six") | OK |
| Other | IRA (ˌaɪˌɑːɹɹˈeɪ), IRS, 401(k) ("four oh one k"), 59½ ("fifty-nine and a half"), "twenty seventeen", MoneyScope | OK |

## 5. Copy
- **Title** (65 characters): honest.
- **Description** (4,895 characters / 4,944 UTF-8 bytes; YouTube allows 5,000): no `<` or `>`. Chapters are included. It ends with Sources and then "Not financial advice."
- **TikTok caption** (889 characters): 6 hashtags (#moneytok #personalfinance #moneyscope included, no #shorts). It has the YouTube line, the key number with source and year, a Source line, and ends "Not financial advice."
- **Tags** (271 characters) and **pinned comment**: fine.
- No product, fund, ticker or "buy" language anywhere. No advice: the video sends viewers to a tax professional.
- Source citations: IR-2025-111 and IR-2026-136 exist with the stated dates. IR-2025-103 is the 2026 brackets release (Oct. 9, 2025). Form 8606 (2026) is final. The 2026 draft instructions exist. Pub 590-A and 590-B (2025) exist.

## 6. Required fixes
None.

## 7. Optional suggestions (not needed to post)
1. **Spouse-coverage precision.** The narration/card at 1:13–1:19 says "High earners with a retirement plan at work just can't deduct it". It is not wrong, so do not re-render for it. If the description is touched, add after "(1) contribute to a traditional IRA and take no deduction": "(above the income limits, people with a plan at work, or whose spouse has one, can't deduct it anyway)". Source: IR-2025-111 / IR-2026-136 deduction phase-outs (2026 spouse-covered MFJ $242,000–$252,000). Mind the byte budget in item 3.
2. **TikTok caption order.** "Have a rollover, SEP or SIMPLE IRA? Talk to a tax professional before you convert." sits between the Source line and "Not financial advice." It could move above the Source line so the caption ends exactly "Source: … / Not financial advice." per PRODUCTION_STANDARDS §5. The current text already ends with "Not financial advice."
3. **Byte budget.** The description is 4,944 of YouTube's 5,000 bytes. Posting must not append anything (links, extra hashtags) or YouTube/Metricool may reject it.
4. **Traceability (only if bytes allow).** The 2018 source line could name the article: "Tax Notes Today, July 11, 2018". Pub 590-B's own URL could be added: https://www.irs.gov/pub/irs-pdf/p590b.pdf
5. **Visual nit.** "WHAT'S NOT IN THE POT" (3:38–3:44) uses green check marks for excluded items; an ✗ or "not counted" mark would read faster. Cosmetic.
6. **Posting step (C) reminder, not a fact issue.** PRODUCTION_STANDARDS §5 asks for YouTube's AI-content declaration "on (synthetic voice)", and copy.md's "YouTube settings" line doesn't mention it.

## 8. Method notes
- research.md and qc.md were read only after the checks above. They agree with these findings.
- The one item that could not be read in its primary document is the House Report footnotes, because the 120,000-character fetch cap stops before page 289. Three independent reproductions agree on the wording, the page and the footnote numbers.
- Scripts and outputs are in /tmp/fc_scripts. Frames are in /tmp/fc_frames, /tmp/fc_mont and /tmp/fc_dense; they are not committed.
