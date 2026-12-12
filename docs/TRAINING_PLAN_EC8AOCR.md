# Training plan for EC8AOCR

Model: EC8AOCR, a cell-level digit-string recogniser for the Nigerian result sheet.
Owner: Anda. Written by Vera Anda.
It trains on the labels that pass the gate in `docs/evidence/C2_STATUS.md`, and it is only as good as they are.

## 1. What the numbers say before any training

Measured on the VPS (4 vCPU, no GPU):

- PP-OCRv6 medium detection: 2.10 s per sheet.
- PP-OCRv6 recognition: 0.128 s per row crop, so about 4.8 s for a 21-row sheet end to end.
- Xiaomi-OCR-0 Q4_K_M: 285 s for 96 tokens and twelve rows, which is minutes per sheet.

So the serving architecture is settled and is not what training decides: detection and recognition at the cell level, VLMs out of the hot path, used only as an escalation on low-confidence rows and in the disagreement queue. Training moves recognition accuracy at fixed latency; it cannot move the architecture, and no plan should pretend otherwise.

## 2. The gate that comes first

The Sentinel set is the only fully read corpus we have: 20 sheets, 15 rows each, 300 cells.

- 240 cells are behind a passing C2 record today (16 of 20 sheets).
- 4 sheets fail C2 on provenance, not on arithmetic: 01, 03, 06 (missing `note` on rows) and 19 (`ink_hand`, 17 C3 errors).
- Their owners read them a second time. Retro-fitted notes are refused, because a label that cannot say who read it is not a label, and a model trained on it inherits the doubt.

**No training run starts until 20 of 20 pass C2 and C3.** A recogniser trained on 240 verified cells and evaluated on 60 unverified ones reports a number that means nothing, and the fix costs a day of reads rather than a week of guessing.

## 3. Task definition

Input: one cell crop, produced by the ink-geometry measurer that already places every box in the Sentinel records. Output: the digit string in that cell, `0` for a closed-loop zero, and an explicit empty for a cell with no ink.

Three labels, not one:

1. the string (`181`, `0`, ``, `-`)
2. the ink class (`hand`, `print`, `none`)
3. an abstention flag

The abstention flag is the product. A recogniser that is wrong but confident is worse than one that says it does not know, because the pipeline sends the second to a human and repairs nothing.

## 4. Data

Three sources, in the order they should be spent:

**Real, gated.** 240 cells now, 300 at 20/20. Then scale by sending the same two-pass reading to more of the 1,200 sheets already on the VPS. Fifteen cells per sheet means 70 more double-read sheets is about 1,000 cells, which is the smallest set worth a fine-tune.

**Synthetic, from real ink.** Render the ballot template at its measured geometry, lift the real ink strokes out of the verified crops through the existing ink mask, composite them into blank cells at jittered offsets, then degrade: blur, JPEG at 40-70, 1-3 degree skew, pen-weight and colour variation, stamp overlap, shadow at the fold. This varies layout and capture without inventing handwriting. It is augmentation, not data, and the test set stays real.

**Semi-supervised, gated by agreement.** Run both passes over the 1,200-sheet corpus; keep a cell only when the two passes agree, the ink geometry is unambiguous, and the sheet's arithmetic closes. These are pseudo-labels. They may train, they may never evaluate, and their share of any batch is capped so a systematic pass-1 error cannot teach pass 2.

Splits are by sheet, never by row: the same sheet's rows share paper, pen, stamp and scan, so a row split leaks and inflates every number. Sentinel sheets are the frozen test set. They are never trained on, at any stage, in any proportion.

## 5. Milestones

**M0. Labels and harness.** 20/20 C2 and C3. A crop extractor that writes `(sheet, position, crop, string, ink, box)` from the records, and an eval harness that prints exact match, per-digit CER, a 10×10 confusion matrix, arithmetic closure rate and the abstention curve. No model yet. Exit: harness reproduces the published Sentinel table byte for byte.

**M1. Baselines.** Zero-shot PP-OCRv6 recognition on the 300 crops, then the same with a fixed preprocessing (ink-centred, normalised height). Exit: two numbers with confidence intervals, and the error list inspected by hand. This is the bar EC8AOCR must clear, and if the bar is already high enough for the product, the honest answer is not to train.

**M2. First fine-tune.** 240 real cells plus synthetic expansion to about 20,000 crops, small recogniser, CPU-feasible settings. Exit: exact match improves over M1 on the frozen set with no regression on blank cells, and the abstention curve does not get worse at the 5% abstain point.

**M3. Scale.** 1,000 to 2,000 double-read cells, pseudo-label batch, one training run per fortnight, one variable at a time. Exit: a model card with the numbers that matter, published as `EC8AOCR` on Hugging Face with Anda Usman as co-author.

**M4. Serve.** ONNX, int8 quantised, measured on 4 vCPU against the 0.128 s/row and 2.10 s/sheet figures. Exit: the deployed pipeline holds its latency and its abstention rate under the load probe that already exists in the checker repo.

## 6. Metrics, and what counts as success

- **Cell exact match** on the frozen Sentinel set, with the sheet-level bootstrap interval. The headline.
- **Per-digit CER and the confusion matrix.** A model that is 95% right and wrong on 1 versus 7 is not usable, because those digits carry the total.
- **Arithmetic closure rate.** Share of sheets where rows sum to total valid, valid plus rejected equals cast, and cast is within accredited. This is the product invariant; a recognition gain that breaks closure is a loss.
- **Abstention curve.** Error rate at 1%, 5% and 10% abstain. Ship the threshold, not the model alone.
- **Disagreement rate** between pass 1 and pass 2, per sheet. This is the queue's load and a product metric in its own right.
- **Latency** at the 95th percentile on 4 vCPU, sheet and row.

## 7. Risks and the answers

- **Twenty sheets from one LGA is not Nigeria.** Handwriting, stamp habits and form versions vary. Mitigation: the 1,200-sheet corpus is spread wider; hold out by LGA in the internal split even though Sentinel is single-source.
- **Label noise at the hard cells.** Sheet 14 row 6 read `8` for days; the printed words cell and the arithmetic were what settled `181`. Mitigation: the confusion matrix is reviewed per class, and any cell where ink geometry disagrees with the transcription goes back to a human rather than into training.
- **Pseudo-label feedback.** A recogniser trained on its own confident output amplifies its own bias. Mitigation: hard cap on pseudo share, two passes with different preprocessing, and evaluation only on human-read cells.
- **CPU-only training is slow.** The recogniser is small enough to fine-tune, but not to sweep. Budget a few GPU hours for M2 and M3 rather than pretending a 4 vCPU box will do a search.
- **A better model that cannot explain itself.** No number ships without a box and an image hash behind it; the report format already forbids a bare total, and training does not get an exemption.

## 8. What this plan refuses

- Training before the label gate is green.
- A VLM in the hot path, at any latency budget.
- Repairing a total to make a check pass.
- Tuning on Sentinel, then reporting Sentinel.
- Publishing a model card without the abstention curve and the confusion matrix.