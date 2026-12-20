# Chapter I OCR review: change list

PDF pages 32–45 (printed 11–24; printed = PDF − 21), reviewed 2026-12-18 against the Elrington scan; doubtful readings compared with the 1639 edition (its pp. 3–12). Line numbers are the annotator's body line numbers. Each item below also has a note on its page.

Full comparison with the 1639 and 1687 editions, with proposed changes to the translation: [OCR_CH1_EDITION_COMPARISON.md](OCR_CH1_EDITION_COMPARISON.md) (2026-12-19).

## Text corrected

- p33 l.10: communesquc → communesque
- p35 fn u: 19. → 18.
- p39 l.11: Simonem Zelotem → SIMONEM ZELOTEM
- p39 l.25: Simonem Petrum, → SIMONEM PETRUM,
- p40 l.8: cælo → cœlo
- p41 fn e: αὑτοῦ → αὐτοῦ; fainam → famam
- p42 header: 21. → 21
- p43 l.4: cœruleis → cæruleis
- p44 l.25: occurrrunt → occurrunt
- p45 header: 1. → I.

## Text unchanged, note added

- p36 l.6: 'Cæsariis' is as printed (for Cæsaris). This passage is not in the 1639 ed. (p.4, PDF 33), so there is nothing to compare. (Later: the 1687 addenda, PDF 516, have 'Cæsaris'.)
- p36 l.20: 'μονον' is printed without accent; 1639 ed. p.4 (PDF 33) has μόνον.
- p37 fn c: '583' is as printed; 1639 ed. p.5 (PDF 34) has 621.
- p37 l.22: 'collogio' is as printed; 1639 ed. p.5 (PDF 34) has the same.
- p40 l.2: 'reversam' is as printed; 1639 ed. p.7 (PDF 36) appears to have the same.
- p40 l.15: 'dereliqueruut' is as printed (turned n); 1639 ed. p.8 (PDF 37) has dereliquerunt.
- p40 fn t: The line-end hyphen of 'an-gustias' is missing in the print; kept. 1639 ed. p.8 (PDF 37) has angustias.
- p41 fn c: As printed; 1639 ed. p.8 (PDF 37) has 'Paris. an. 1546. & 1556. & Basil. an. 1558.'
- p43 fn i: '53' is as printed; 1639 ed. p.10 (PDF 39) has 54.
- p43 fn l: '102' is as printed; 1639 ed. p.11 (PDF 40) has 302.
- p44 fn q: 'epigram. 4.' is as printed; 1639 ed. p.12 (PDF 41) has 5.
- p45 fn r: '63' is as printed; 1639 ed. p.12 (PDF 41) has 62.

## Paragraph marks removed (line not indented in print)

- p40 l.26: removed
- p43 l.12: removed
- p43 l.34: removed

## Joined letters and phonetic small capitals replaced with plain letters

- p34 l.3: aﬀulsit: → affulsit:
- p34 l.5: ﬁnes → fines
- p34 l.24: ﬁdem, → fidem,
- p34 l.26: ﬁrma- → firma-
- p36 l.3: Iɴᴅᴏs → INDOS
- p36 l.4: Bʀɪᴛᴏɴᴇs → BRITONES
- p36 l.29: Bʀɪᴛᴀɴ- → BRITAN-
- p36 l.30: ɴᴏs, → NOS,
- p36 l.35: Jᴀᴄᴏʙᴜᴍ → JACOBUM
- p43 l.4: Ruﬃna → Ruffina
- p43 l.27: Ruﬁna → Rufina
- p43 fn m: ﬁnem. → finem.

## Straight quotes made curly

- p35 l.3: quotes
- p35 l.6: quotes
- p35 l.11: quotes
- p35 l.12: quotes
- p35 l.18: quotes
- p35 l.20: quotes
- p35 l.30: quotes
- p35 l.33: quotes
- p42 l.5: quotes
- p42 l.9: quotes
- p42 l.15: quotes
- p42 l.17: quotes
- p42 l.18: quotes
- p42 l.20: quotes
- p42 l.27: quotes

## Carried into the translation (2026-12-18)

- Checked in the Toronto copy of Elrington: p41 fn e reads famam and αὐτοῦ. 1639 does not have this passage. At p35 fn u that copy has the same worn figure; 18 rests on 1639 and the verse quoted, and was confirmed by Paul.
- Latin corrected in `segments_sentences_xpage_reconciled_ch1.jsonl` (15 units) and in the matching current records of `layout_markup.jsonl` (11). Straight quotes were left there, since the PDF export already prints them curly.
- English changed in two footnotes only: p35 fn u (Rom. 10:18) and the Greek in p41 fn e. See H-09 and H-10 in `human_edits.md`.
- The translator's note on p40 (Psalm 19) now quotes "A summo cœlo", in both notes files. Its earlier Gemini check is marked not current, since the note text changed.
- Rebuilt: `antiquitates_ch1_B` (39 pages) and `antiquitates_ch1_B_notes` (46 pages, 52 notes); no warnings. Compared with the previous PDFs, the only text differences are these corrections and re-wrapped lines.
- Not changed: Edition A and its files, the separate candidate, judge and experiment files, and the Latinist review sample, which keep the earlier Latin.
- Added later the same day: the three paragraph breaks removed on p40 and p43 had not reached the PDFs, which take paragraphs from `layout_markup.jsonl`. Corrected there in Latin and English, and both PDFs rebuilt.
