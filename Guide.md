# Evaluating Adaptive Guidance and Content in Extended Reality | Analysis guide

## R43 reading guide

Bracketed citations in this guide, the article, the PDFs, Source_checks.md, Author_verification.md, coding/Agreement.md, coding/Register_comparison.md and appraisal/09_revision.md follow the article. The original forms, numerical data, historical files and source code retain archive IDs. Use reference_map.csv to join archive_id to citation and results/28_case_crosswalk.csv for the 62 cases. R37 identifies the original form transcription release.

Electronic_Appendix_A.pdf expands the comparisons in Sections 6.1–6.8. Table_S1.pdf explains disputed coding profiles in Section 7.3. Tables S2 and S3 are available separately and in Appendices B and C. Appendix D contains descriptive Tables S4 and S5 and Figure S1. Table_S4_S5.pdf supplies the shared page once.

This package supports the analysis revised 17 December 2026. Read results/10_case_index.csv for the purpose, source location and principal limitation of each of the 62 reports. Then join results/11_decisions.csv on reference to examine all 64 analytical decisions. Other cited examples, including five additional IEEE full-text checks, contribute no extra rows.

## What the records represent

The 65 entries in data/11_decisions.csv describe the original register. Its provenance field distinguishes 48 entries coded with AI assistance from 17 reconstructions. The verification field in data/14_appraisal_62.csv describes the status **at extraction**. The subsequent check covered the decision register. It did not amount to two independent assessments of every outcome in all 62 reports. The nine selected risk judgments are discussed in appraisal/09_revision.md. The authors used generative AI to assist with preliminary screening, record retrieval and linkage, extraction, classification, appraisal, synthesis, analysis code, figures, device and reference checks, drafting and revision. Two readers independently assessed decision boundaries and primary roles without AI on the 20-report sample. See Author_verification.md.

The case index and blank instruments use a short title for DataliVR [18]. Its DOI and the full citation remain available. The last column in reference_map.csv records model identifiers from the original case notes for the seven affected publications. These identify systems used by the cited studies. A blank field does not establish that a study omitted model information. The role assignments, classifications, numerical inputs and returned forms are unchanged.

## Analytical decisions

* Each report came from a fixed archive, with 45, nine, five and three cases added in four successive rounds. Analytical use describes how that case contributes here. It does not reconstruct an undocumented original screening rationale.
* Description is conditional on case availability. Each decision is counted once in the main results. The equal-report calculation divides a report's weight across all its decision rows. A report can contain two roles. Columns for reports with a role can therefore overlap. In contrast, the three weighted shares sum to one before rounding.
* The grouping variable is the published report, with no assumption that all cohorts are distinct. Display, input, primary role, intervention and phase are mutually exclusive within each dimension. Method flags can overlap. A zero flag means the extraction did not confirm use of the method.
* Entries [36, 42, 43, 44, 45] have summary-level notes in the register. Display uncertainty affects [68, 69]. [36] has a version-date issue. Results file 01 retains each sensitivity condition, including extra checks not presented in the text.
* The tables in data preserve the archival classifications with the presentation changes documented above. Historical status labels are not final eligibility decisions. The source field indicates coding round. Blank paired-code fields describe the original archive. They do not record the subsequent author check. Some raw field names and original case notes are in Turkish. The main analysis tables in results use English.

## What can be reproduced

Run the following commands from this folder with Python 3, pandas, Matplotlib, SciPy, NumPy and jsonschema installed.

    python recompute.py
    python figures.py
    python events.py
    python measurement.py
    python policy_example.py
    python coding/verify_returns.py
    python coding/check_summary.py
    python coding/compare_profiles.py
    python diagnostics.py
    python check_events.py
    python archive_audit.py

The first script verifies identifiers and the IEEE draw, and generates results 01–16. The second makes four main figures and Figure S1 in Appendix D. The next two test nine event sequences, six bounded measurements and three policy calculations. These event and policy tests use synthetic inputs. The fifth command calculates the simulated policy example from Section 8.2. The next two rebuild the paired labels from the transcriptions and calculate agreement, intervals and profiles. The eighth command reconstructs the retained and shared-profile alternatives in Appendix D, Table S5. The two Word forms were checked against the workbook and the published coefficients recomputed. Read coding/Agreement.md for the observed contingency table and coding/Register_comparison.md for the separate 20-report comparison. SHA256SUMS identifies the distributed version.

Files 01–05 in appraisal are historical. Current files 06–09 supersede the former overall judgment for [113]. The original assessments refer to nine selected randomized outcomes and their 45 domain judgments. These are retrospective, AI-assisted judgments. The nine SWiM items describe their presentation and limitations. No pooled effect or independent RoB 2 agreement estimate is claimed. The nine synthetic timing fixtures have no relation to the nine outcomes.

See history/Scope.md for source counts, query limitations and the relationship to the unfinished original search. The coding and interpretive judgments cannot be reproduced from metadata alone. The scripts reproduce calculations on the supplied classifications. Check primary publications before relying on a case-level inference.

## Reading the revision

* Start with results/11_decisions.csv for target display codes, the verbal, spatial and mixed or unresolved guidance split, ordered roles and the compute and timing evidence. Unknown means unconfirmed in this extraction. The archive in data/11–14 preserves the original coding. See Source_checks.md for corrections to [50, 96].
* Results 13–16 contain the candidate IEEE counts, case rounds, guidance cross-tabulation and overlapping functions. Counts by function can sum to more than 64. The secondary classification concerns a functional reading of the pipeline, without claims about hidden reasoning. Alternative readings of [42, 104] are recorded separately.
* Read appraisal/09_revision.md before interpreting earlier SWiM and RoB 2 files. The coding folder contains de-identified transcriptions of the two returns in coding/transcribed, blank CSV import templates, a case-to-reference key for the completed exercise, a protocol and scripts. Keep the key separate from readers. The single-author verification and the two-reader assessment are distinct. See Author_verification.md.
* To verify this copy, run sha256sum -c SHA256SUMS before rerunning any scripts. Scripts reproduce tabulations from coded decisions. They cannot independently verify judgments against licensed material.


## Which records changed?

The original data/11_decisions.csv has 65 rows. Recompute the 64 current rows from it with recompute.py. In [46] G3662-D2 updates the mapping in G3662-D1. Its online correction is retained as part of G3662-D1 and the count of separate selection decisions falls from 12 to 11. In [54] the new signal_note specifies fNIRS, keeping the physiology count at seven. The archival sampling strata, form responses, nine appraisals and 62 report identifiers are unchanged. See Table_S1.pdf and coding/resolutions.csv for all 12 source decisions. The earlier author check applies to the original 65 records.

For the agreement audit start with coding/transcribed. Each CSV reproduces 21 records from the corresponding de-identified Word transcription in the journal supplement. The two readers’ labels are independent of the subsequent resolution. The blank forms one level above are for future use. Initial judgments, even those contradicted by a source, are preserved. No name-to-coder key is distributed. The authors can disclose identities privately to the editor upon request. The analytical resolutions are separate from the original forms and do not constitute a new independent human coding round.

## Six-report comparison in Section 7.3

Article Table 12 separates role changes from boundary changes in a sensitivity analysis using the coders’ shared role profiles for [44, 58, 59, 60, 77, 115]. The same 62 reports enter each row. The number of decisions falls by two because the two coders each counted a single decision in [58] and [59]. Reports [46] and [70] retain their source-reviewed profiles in both rows. No new coding round is implied. Table 11 still uses pre-resolution pairs.

* Table_S1.pdf gives the source rationale for all 12 disputed profiles.
* results/17_profile_changes.csv gives each report’s primary and alternative profiles. Deltas subtract the main analysis from the alternative.
* results/18_role_sensitivity.csv gives the two profile scenarios underlying the first and third rows of Table S5.
* coding/compare_profiles.py reconstructs the comparison from results/11_decisions.csv and coding/revision_profiles.csv. The agreement scripts regenerate the latter file from the transcriptions.

## Electronic appendices and secondary checks

Electronic Appendix B includes a reporting crosswalk and Table S2 with the 62 reports. Electronic Appendix C carries the outcome-level appraisal, Table S3 and the narrative synthesis summarized in Section 7.5. The nine selected results were not prospectively sampled. The searchable case titles, coded decisions and outcomes remain in their original tables.

diagnostics.py writes files 19–23. File 19 identifies one shared position per single-decision archived report. It includes the submitted joint absence in [70] and excludes unilateral additions in [53, 54]. In file 20 each unweighted kappa compares that reader with the archive. This secondary comparison is conditional on the strata defined in coding/Protocol.md. It measures role agreement on common positions only. File 21 retains whole-report profiles for the eight shared disagreements. File 22 records evidence available in the extraction, with no general inference from missing information to absence in the original study. Targeted hardware descriptions and source links for 14 reports appear in data/device_checks.csv. Additional display flags use the display examples in Sections 4.3 and 6, Electronic Appendix A and the notes on participants and devices in data/11_decisions.csv. File 23 preserves the order of the six multi-operation readings. The readers did not independently validate these chains.

The event schema describes a proposed record. Run check_events.py with jsonschema installed for five synthetic fixtures. See Event_record.md for definitions. These checks evaluate arithmetic and structure only.


## Additional files

archive_audit.py checks the 21 documented display records (24), the retrospective rule for the six observed chains (25), all 64 roles under the last-operation convention (26), a reproducible ten-report sample for possible unaided extraction (27), and the two identifiers for each included report (28). These derived files use the stable archive numbers under reference and the new bibliography numbers under citation. The chain check uses hand-specified interpretations of existing rationales. It is a check of internal consistency only.

instruments/ contains blank instruments for the full 62-report exercise and an optional ten-report human audit. Do not distribute the coordinator keys or the archive to readers. No new human results are asserted. Reference_Check.csv is a citation lookup and records the scope of bibliographic checking. Discovery links vary in source quality. A matching search result is not a full byline or retraction check.


## Interpretive uncertainty

A dagger in the article refers to a disputed coding profile in Table S1. It does not flag a problem with the cited publication. The same author verified the register and resolved disputes with it. The two six-profile scenarios are equally plausible. Only one has been used for the main exposition.

The hand-assigned boundary types in result 25 explain existing labels by construction. Result 29 joins the six chains to the matched rows of coding/pairs.csv. The readers did not use the proposed rule. They agreed with the retained label for [78] and both preferred Generate for [54] and [77]. File 30 documents the denominators in Section 5.8. The nine records with calibration or validation notes and the eleven documented parallel randomized designs are distinct subsets. Unconfirmed exposure matching is not evidence of mismatching. The R39 draw seed is frozen for comparability. No unaided extraction has been performed.


## Reading the new materials

In Figure 2 the dashed path represents the review authors’ interpretation of the assessment. Both readers identified the generated answer. A dagger in the article marks a report whose decision profile was disputed, as detailed in Table S1. Repeated citations of a report refer to the same dispute.

The Rule16 files in instruments/ support the prospective test in Section 5.6. The six chains and 12 disputed profiles overlap in [54] and [77]. Each reader form contains the 16 distinct reports once in a different order. Rule16_Protocol.txt explains the steps. The prospective keys, comparison files and analysis plan remain in the journal supplement. These are blank instruments. No new independent reading, ten-report extraction or optical headset validation was conducted.

The last columns of Reference_Check.csv record bibliographic changes and their basis. Online publication details have been retained when final pagination or a volume could not be confirmed. This check does not assess the validity of the cited results.
