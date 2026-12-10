# Progress Log

## Day 1 — 2026-12-07

### Objective
Frame the Nigeria Health Intelligence Project and create an evidence-backed project workspace.

### Completed
- Checked that VS Code opens.
- Confirmed Git and Python are available.
- Confirmed GitHub sign-in and checked the configured Git commit name and email.
- Created the local project folder and initial repository structure.
- Created the private GitHub repository and uploaded the project.
- Wrote the README, project charter, research questions, data dictionary, and safety documentation.
- Added three authoritative sources to `research/source_log.csv`.
- Checked the cancer and hepatitis claims against their original sources.
- Corrected the WHO source title and publication year in the source log.
- Created a cancer baseline evidence note and checked its figures and methods against the IARC fact sheet.
- Documented that a single baseline year does not establish a trend.

### Not yet completed
- No trend analysis or structured dataset.
- No application prototype.
- Fewer than 15 sources have been reviewed.
- Uterine fibroids still need a source review.

### Blockers
- Need comparable multi-year data for trend analysis.
- Need more high-quality sources and a fibroid evidence review.

### Next step
Continue the evidence review, then build a small structured dataset and assess data quality.

### Reflection
Add your own answers after thinking about today:

1. What did I understand better today?
2. What was difficult?
3. Which AI-generated output did I verify or correct?
4. What assumption did I avoid making?
5. What do I need to learn next?
6. What evidence shows that Day 1 is complete?

## Day 2 — 2026-12-10

### Objective
Convert verified health evidence into a structured dataset and validate it with Python.

### Completed
- Created a 10-record Nigeria health baseline dataset.
- Preserved source IDs, years, units, and limitations.
- Added a CSV validation script and a summary script.
- Ran both scripts successfully.
- Recorded that this baseline does not establish historical trends.

### Key learning
Counts, rates, percentages, and prevalence must be stored as distinct measures.

### Blockers
- Need comparable multi-year data.
- Need a separate evidence review for uterine fibroids.

### Next step
Review data quality, then look for comparable historical data.

## Day 4 — 2026-12-10

### Objective
Improve data checks, error handling, and repeatable reporting.

### Completed
- Strengthened the dataset validator.
- Tested that it catches an invalid unit.
- Checked the app’s missing-file message.
- Generated and inspected the evidence report.
- Documented health-data quality limitations.

### Key learning
A script can check data structure, but people still need to verify what the source means.

### Blockers
- The dataset is too small for trend analysis.
- Comparable multi-year data and a fibroid evidence review are still needed.

### Next step
Begin a carefully defined comparison using data that can be compared fairly.