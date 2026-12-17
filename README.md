# Evaluating Adaptive Guidance and Content in Extended Reality

This repository supports a critical review of **62 selected reports**. A report can describe several decisions. The original register contains 65 rows. The reviewed analysis counts 64 decisions after merging two descriptions of the same control process. A sensitivity analysis counts 62 decisions when six disputed profiles follow the readers’ interpretation.

## Where to start

| Question | Files |
|---|---|
| Which reports and decisions were analyzed? | [Case index](results/10_case_index.csv) · [Analyzed decisions](results/11_decisions.csv) · [Citation crosswalk](results/28_case_crosswalk.csv) |
| How did the two readers agree? | [Protocol](coding/Protocol.md) · [Transcribed returns](coding/transcribed/) · [Alignment](coding/alignment_key.csv) · [Agreement](coding/Agreement.md) |
| What changes under other interpretations? | [Table S1](Table_S1.pdf) · [Resolutions](coding/resolutions.csv) · [Role sensitivity](results/18_role_sensitivity.csv) |
| What evidence supports each outcome? | [Appraisal notes](appraisal/09_revision.md) · [Outcome register](appraisal/07_current_outcomes.csv) · [Appendix C](Electronic_Appendix_C.pdf) |
| What was measured or simulated? | [Event record](Event_record.md) · [Synthetic examples](synthetic_traces.json) · [Timing checks](results/synthetic_bounds.csv) |
| Which limits apply to the search? | [Scope](history/Scope.md) · [Source checks](Source_checks.md) · [Author checks](Author_verification.md) |

Read the [analysis guide](Guide.md) for the individual commands, archive identifiers, remaining uncertainties and table definitions. Appendices [A](Electronic_Appendix_A.pdf), [B](Electronic_Appendix_B.pdf) and [D](Electronic_Appendix_D.pdf) document comparisons, cases and archive descriptors. All core calculations run from text files, even if a reviewer interface hides PDFs or images.

## Reproduce the analysis

Use a local copy with the directory structure intact. In a fresh Python 3.12 environment, run the following commands from the repository root.

```sh
python -m pip install -r requirements.txt
python reproduce.py
```

The second command runs eleven scripts in a temporary directory with no precomputed results. It compares the regenerated CSV tables, paired labels, profiles and agreement statistics with the supplied copies. It also checks that five figures were rendered. Figure pixels can vary with fonts. The original files remain unchanged. Network access is unnecessary once the dependencies are installed.

For an exact copy of the distribution, run `python reproduce.py --integrity` to check file hashes separately. A hosting service may change line endings or redact terms. In that case compare the affected files with the original distribution before interpreting any differences.

## Scope and privacy

The analysis uses the supplied classifications. It cannot establish complete search coverage or independently validate source interpretations. Two readers evaluated decision boundaries and primary roles in 20 reports. The 42 rows in the two CSV exports preserve their recorded entries, including two unilateral decisions and the shared absence. The original Word transcriptions accompany the journal submission. Historical case codes map reports to decisions. They do not identify the readers.

The [blank instruments](instruments/) illustrate proposed follow-up work. Prospective allocation keys and adjudication materials remain separate. Do not give this repository to a reader expected to be blind to the previous decisions. No new independent coding, unaided extraction audit or headset measurement is claimed. Synthetic traces are test fixtures only.

The repository contains derived research records and citations. Publishers’ full texts, unrestricted vendor exports, author contact details and a reader identity key are outside its scope.
