# Source acquisition and page-locator rules

Use this reference when inputs include PDFs, mixed text/PDF sources, tables, or figures. The purpose is reliable evidence acquisition without consuming the writing budget on unnecessary rendering.

## PDF text extraction

Create one layout-preserving UTF-8 extraction per needed PDF:

```bash
pdftotext -layout "paper.pdf" "work/paper.txt"
```

Do not assume extraction succeeded because a file exists. Check that the output is nonempty and inspect the title/abstract, section headings, relevant results, limitations, and references. Form-feed page breaks in the extraction can help map propositions to physical PDF pages; verify the mapping on cited pages.

If a readable parsed representation is already supplied by the runtime, it may be used, but the actual PDF remains the authority when metadata, values, or page layout are ambiguous. No answer layer should be assumed.

## Metadata from the same work

Use the article's first page, header/footer, or official metadata page to verify authors, year, title, venue, and DOI where present. A citation in another paper is secondary evidence and may contain errors. Do not merge metadata from different versions merely because titles are similar.

When preprint and published versions differ, identify which supplied version supports the claim. Record unresolved year/venue conflicts instead of silently selecting one. Missing metadata remains missing unless the task permits and supplies a reliable lookup route.

## Results, tables, and figures

Use `-layout` extraction to inspect columns and units. For every result selected for writing, preserve:

- physical PDF page and table/figure identifier;
- subject, dataset/population, condition, and comparator;
- metric, units, direction, and uncertainty;
- explicit limitations and whether a result is absent rather than negative.

If columns are interleaved or values are ambiguous, render the relevant page only:

```bash
pdftoppm -f 3 -l 3 -png -r 150 "paper.pdf" "work/paper-page"
```

Inspect the rendered page alongside the text. Do not infer a numerical value from a visual trend when the table/caption does not report it. Figure captions can establish what was evaluated but not an unreported numerical result.

For current-work PDFs, prioritize methods, contribution statements, results tables, figure captions, and limitations. Every proposed contribution must map to one of these current-work locations.

## Sparse or scanned pages

If a needed page has little or no extracted text, first verify that the page is actually scanned rather than using a different encoding. Render it for visual inspection and use OCR only if available and necessary. OCR output requires checking against the page image, especially for numbers, symbols, author names, and years.

Try one available alternative extraction/rendering route after a failure. If the evidence remains inaccessible, state exactly which required claim or section cannot be supported. Do not substitute generic prose or bibliographic guesses.

## Compact locator format

A useful evidence row records:

`claim ID | proposition | actual file | physical PDF page | section/table/figure | extraction/view used | support | qualifier`

Examples of locator semantics:

- `S1, PDF p. 2, Table 1, pdftotext -layout + rendered page` for a checked numerical result;
- `S2, PDF p. 1, abstract, text extraction` for abstract-only claims;
- `C0, PDF p. 4, Figure 2 caption` for a current-work contribution boundary.

These locators belong in the evidence artifact, not in clean manuscript citation strings.

## Budget control

Extract and inspect only pages needed for the task. Do not routinely render whole documents, perform repeated OCR, or create unrequested preview artifacts. Save the extracted evidence notes and a complete draft before extended table/figure investigation. An inaccessible optional detail should be disclosed rather than consuming the entire runtime.
