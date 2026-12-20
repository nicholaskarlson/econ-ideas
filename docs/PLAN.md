# The measurement plan

Version 0.1, December 2026. Published before any counts are made. Any
change to this plan after it is published is recorded in the "Changes"
section at the end, with its date and reason, before the data it would
affect are collected.

## 1. The questions

- **Taught:** what students meet, in courses, textbooks and exams.
- **Held or used:** what working economists accept, or use in their
  work. A forecaster shows a school in the model the firm runs as much as
  in anything said on a survey, and one model can combine parts of
  several schools.

The two can differ, so they are measured apart.

## 2. The groups

Each group is measured on its own, and figures for different groups are
never added together. Counts, where they exist, are in `data/frames.csv`
with their sources.

| Group | Taught | Held or used |
| --- | --- | --- |
| College teachers of economics | Syllabi; textbook pages; named courses in catalogs | Surveys of economists; what each school publishes |
| Government economists (federal, state, local) | — | The models agencies publish and use |
| Business economists | — | Surveys of business economists; published descriptions of commercial forecasting models |
| Students (high school, AP, college) | The AP course framework; state standards; the textbooks in use | — |
| Readers in business and public life who study economics on their own | — | Attention, not belief (section 4.6) |

## 3. Recognizing a school

A course, a text, a person's answer or a model is matched to a school
by **agreement with statements** drawn from the school's own works. The
statements are in `data/codebook.csv`; the rules for writing, checking
and changing them are in `docs/CODEBOOK.md`. No count is made with a
statement that is still a draft.

Many people and texts agree with statements from several schools, so
shares need not add to 100 per cent. That is reported as a finding.

Each school also has a short list of **terms** (its name, and names its
own writers use for its central ideas) for counting pages, courses and
mentions. The terms are listed in `docs/CODEBOOK.md` and are open for
comment like the statements.

## 4. The measures

Each measure is listed with its known lean. The lean is printed beside
every figure the measure produces.

### 4.1 Syllabi

- **Source:** Open Syllabus, a collection of course syllabi gathered
  mostly from public university websites.
- **What is counted:** how many syllabi assign each title on a fixed
  list. The list is made by rule, not by choice: Open Syllabus's own
  most-assigned economics titles, plus every work on the series'
  "Where to read each school" list.
- **Known lean:** only syllabi posted in public; Open Syllabus estimates
  that it holds about 6 per cent of US courses. A title on a syllabus may
  be there to be argued with.

### 4.2 Textbook pages

- **Source:** the principles textbooks most often assigned, by 4.1.
- **What is counted:** index entries and pages for each school's terms.
- **Known lean:** pages measure attention, not agreement. A textbook can
  give a school a page in order to criticize it.

### 4.3 College catalogs: a random sample

The only direct measure of whether a school is taught as a named course.

- **Frame:** degree-granting institutions in the federal list of
  colleges (IPEDS, US Department of Education) in the 50 states and the
  District of Columbia, in the latest year published when the sample is
  drawn.
- **Strata:** four groups, from the institution's Carnegie
  classification in IPEDS: doctoral universities; master's colleges and
  universities; baccalaureate colleges; associate's colleges. Other
  classes are left out and their number reported.
- **Sample:** 25 institutions per stratum, drawn by simple random
  sampling without replacement, by a published program with a published
  seed, together with 10 reserves per stratum in drawn order. A drawn
  institution whose catalog cannot be found online is replaced by the
  next reserve, and the replacement is reported.
- **What is recorded:** the catalog year; the number of economics
  courses; every course whose title or description uses a school's terms;
  and whether the description of the principles course names any school.
- **Coding:** each catalog is coded twice, independently, and the
  agreement between the two codings is reported (Cohen's kappa) with
  every disagreement listed.
- **Estimates:** for each stratum, the share of institutions offering at
  least one course named for each school, with a 95 per cent interval
  (Wilson). A national figure weights the strata by their counts in the
  frame. With 25 per stratum the intervals are wide; that is reported,
  not hidden.
- **Known lean:** most teaching of the schools happens inside general
  courses, which a catalog does not show.

### 4.4 Surveys of economists

- **Sources:** published surveys of members of the American Economic
  Association (rounds of 1976, 1990, 2000, 2011 and 2020–21); the Clark
  Center's Economic Experts Panel; the National Association for Business
  Economics policy surveys.
- **What is counted:** agreement with each survey statement that matches
  a codebook statement. Each match is made by two coders independently,
  and each match, with its wording side by side, is published.
- **Known lean:** who answers may differ from who does not, and a
  statement worded by others may not be one a school's defenders would
  sign. Where a school has objected to a survey's wording, the objection
  is printed beside the result.

### 4.5 Models in use

- **Sources:** the published documentation of models used by public
  agencies and of commercial forecasting models, where published.
- **What is recorded:** which codebook statements each model builds in.
- **Known lean:** only published models; a model is a tool, and its
  users may hold other views.

### 4.6 Attention

- **Sources:** page views of each school's Wikipedia article (from 2015);
  mentions in digitized books (to 2022); bestseller lists; library
  holdings; mentions in the *Congressional Record* and the affiliations
  of witnesses before Congress, counted the same way for every school.
- **Known lean:** attention is not agreement. A school in the news draws
  its critics' attention too.

### 4.7 Research output

- **Source:** working papers and articles classified by *Journal of
  Economic Literature* codes.
- **Known lean:** one code, E12, covers Keynesian, Post-Keynesian and
  Modern Monetary Theory work together, so a sample under each code is
  sorted by hand before anything is counted.

## 5. What will be reported

- For each group and each school, a range across the measures, not a
  single number.
- No totals across groups.
- Where measures disagree, the disagreement is reported as a finding.
- Earlier years, with the same tools, where the records allow.
- Every school measured with the same instruments. No labels for today's
  political camps.
- Every figure with its source, the date it was read and the program
  that computed it.

## 6. Timetable

1. The plan, the codebook and the data on group sizes are published
   (January 2027, with the course guide's version 1.0).
2. The plan stays open for comment for at least 60 days. Every objection
   is answered in the discussion, and every change is recorded below.
3. Statements become final by the rule in `docs/CODEBOOK.md`.
4. The catalog sample is drawn, by the published program and seed.
5. The counts are made and published here, with their programs, and
   summarized in the course guide's next version.

## Changes

None yet.
