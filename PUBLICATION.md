# Publication and citation

Cite the full title, archive identifier, first release date and stated revision. Link to the PDF at the cited Git commit. For a continuously updated reference use the identifier anchor in the [catalogue](CONTENTS.md), for example [M0002](CONTENTS.md#m0002). The repository maintainer is a pseudonymous custodian. Retain the credits in each manuscript.

## Adding a manuscript

1. Allocate the next unused number in [catalogue.json](catalogue.json), prefixed with M and padded to at least four digits. Never recycle a number. Copy an entry as a template, omit `legacy` and `history`, and clear the lists of associated materials. Assign one primary family and use identifiers for cross-references.
2. Transcribe the full title from the manuscript. Use a lowercase ASCII title slug separated by hyphens followed by the verified first public release date in YYYY-MM-DD form. Record the date in `published` and the printed date line in `edition`. Check both against the public release record. Keep the directory and identifier stable through revisions.
3. Place the standalone AMS source at `preprints/<directory>/build/main.tex` with a single-line title command and date. Include references, credits, required license notices and figures. In a clean copy of the build directory run `latexmk -pdf -halt-on-error main.tex`. Inspect the typeset pages, extracted text, links, metadata and attachments before copying the result to `paper.pdf` one level above. Omit personal bylines and PDF author metadata.
4. State the result, restrictions, external inputs and verification limits. Link only applicable modules and programs. Register declarations, proof bindings, axioms and the actual compilation record in the Lean indexes. Document exact commands and missing witnesses in the checks directory.
5. Run the commands below at the repository root with Python 3.11 or newer and assertions enabled. The link checker needs a full Git clone and Poppler’s `pdfinfo`. Review all generated changes. Stage the approved files explicitly, then regenerate and stage the manifest.

```sh
python3 tools/catalogue.py
python3 tools/verify_bindings.py
python3 tools/links.py
# After staging the reviewed files
python3 tools/checksums.py
git add SHA256SUMS
git diff --cached --check
```

Before publication, check links, replay affected proofs and programs, review attribution and privacy, and verify the complete staged inventory. Keep build products and private review material outside the release.

## Prints

A print is a self-contained paper prepared from one or more manuscripts. Place it at `prints/<title-slug>-<YYYY-MM-DD>/` with `paper.pdf`, `build/main.tex`, a README and any program it needs. It must prove its results without citing other archive manuscripts as inputs. State the source identifiers, what changed in the mathematics, and the extent of review. Add it to the [index](prints/README.md), set the `print` field of each source record in [catalogue.json](catalogue.json), and record it in [HISTORY.md](HISTORY.md). A print receives no new M number. Cite its title, edition date and Git commit together with the source identifiers. The rules on credits, bylines, revisions and withdrawals apply unchanged.

## Revisions and withdrawals

Record substantive changes and corrections in [HISTORY.md](HISTORY.md). Add the previous full commit hash to the record’s `versions` array before replacing a canonical PDF. Update the printed revision and explain changes in scope. Keep only manuscript directories and the title index in `preprints/`. Put earlier source formats in each manuscript’s `archive/` directory. Pin companion citations to a published Git commit. A typesetting rebuild alone does not create a mathematical revision.

For withdrawal, retain the identifier and a prominent notice explaining the gap on the manuscript page and in the catalogue. Preserve a commit link to the withdrawn text and flag affected dependencies. Give a distinct work its own identifier.
