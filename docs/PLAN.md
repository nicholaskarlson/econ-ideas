# The measurement plan

Version 0.1, December 2026. Published before any counts are made. Any
change to this plan after it is published is recorded in the "Changes"
section at the end, with its date and reason, before the data it would
affect are collected.

## 1. The questions

- **Taught:** what students meet, in courses, textbooks and exams.
- **Accepted:** what working economists believe.
- **Used:** what methods their work relies on. A firm's forecasting
  model shows the methods its forecasts use, and one model can combine
  parts of several schools; what the firm's economists believe is the
  second question, not this one.

The three can differ, so each is measured and reported on its own.

## 2. The groups

Each group is measured on its own, and figures for different groups are
never added together. The groups are illustrative and partly overlap: a
government economist may also teach, and a student may also read on the
side. Counts, where they exist, are in `data/frames.csv` with their
sources, each with its own population, place and date (job titles, for
example, are not the same as these groups).

| Group | Taught | Accepted, or used in work |
| --- | --- | --- |
| College teachers of economics | Syllabi; textbook pages; named courses in catalogs | Surveys of economists; what each school publishes |
| Government economists (federal, state, local) | — | The models agencies publish and use |
| Business economists | — | Surveys of business economists; published descriptions of commercial forecasting models |
| Students (high school, AP, college) | The AP course framework; state standards; the textbooks in use | — |
| Readers in business and public life who study economics on their own | — | Attention, not belief (section 4.6) |

## 3. Recognizing a school

The main measure is **agreement with statements** drawn from each
school's own works. The statements are in `data/codebook.csv`; the
rules for writing, checking and changing them are in
`docs/CODEBOOK.md`. No count is made with a statement that is still a
draft.

Agreeing with a statement is not the same as holding a school's theory.
The plan reports agreement with each statement as worded, and labels no
person, course or model an adherent of a school. No one statement can
win every defender's assent, so each is tried with several of the
school's own writers and readers, disagreements about wording are
published beside the counts, and agreement is never reported as one
share for a whole school. Where a school's position joins two claims
(lending to sound banks in a run, and insurance of deposits), each is
asked separately. Many people and texts
agree with statements from several schools, so shares need not add to
100 per cent.

Where a survey asks people to name a school, the labels are recorded as
given, more than one may be named, and none is forced: the labels are
ambiguous and overlap. Content (pages, courses, the equations of a
model) is coded for the methods and topics it shows, separately from
anyone's stated commitments, and the coding rules and the uncertain
cases are published.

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
- **Known lean:** only syllabi posted in public. Open Syllabus puts its
  coverage at around 6 per cent of the US curricular universe, cannot
  map its syllabi to class size or enrollment, and does not know how
  representative they are. A title on a syllabus may be there to be
  argued with.

### 4.2 Textbook pages

- **Source:** the principles textbooks most often assigned, by 4.1.
- **What is counted:** index entries and pages for each school's terms:
  the space each school is given in the books sampled.
- **Known lean:** space measures attention, not agreement, and not what
  students actually read. A textbook can give a school a page in order
  to criticize it.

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
- **Known lean:** teaching of the schools may also happen inside general
  courses, which a catalog does not show; the content coding (4.2) will
  estimate how much.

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
  recognize as theirs. Where a school has objected to a survey's wording, the objection
  is printed beside the result.

### 4.5 Models in use

- **Sources:** the published documentation of models used by public
  agencies and of commercial forecasting models, where published.
- **What is recorded:** which codebook statements each model builds in.
- **Known lean:** only published models; a model shows the methods in
  use, not its users' beliefs, and its users may hold other views.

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
- **Known lean:** a code names a topic, not a belief. One code, E12,
  covers Keynesian, Post-Keynesian and Modern Monetary Theory work
  together, and work on a school can also sit under other codes (papers
  on Modern Monetary Theory, for example, under E62 and B52 as well). So
  the relevant codes are searched, and a sample under each is sorted by
  hand, by published rules, before anything is counted; no count by code
  is a count of adherents.

## 5. What will be reported

- Each measure on its own, with its unit, population, date and
  uncertainty. A range is given only for measures of the same quantity
  with comparable denominators; a survey share, a page share and a
  syllabus count are never made the two ends of one range.
- No totals across groups.
- Where measures disagree, the report says so, and asks first whether
  the disagreement comes from different populations, different concepts
  (teaching, use, attention and belief are different things) or error in
  measurement, before reading anything into it.
- Earlier years only where the questions and populations can be shown
  to be comparable; other rounds are given as historical context.
- The same rules of sampling and reporting for every school, with
  questions each school recognizes beside the common ones. No labels for
  today's political camps.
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

- **20 December 2026, before publication.** After the second blind read
  of the course guide, which questioned several claims on its page on
  teaching and holding: section 1 (models and beliefs), section 2
  (overlapping groups), section 3 (agreement is not adherence;
  self-labels; content coded apart from commitments), sections 4.1,
  4.2, 4.5 and 4.7 (the leans), and section 5 (no range across unlike
  measures; disagreements investigated; earlier years only where
  comparable; school-recognized questions).
- **20 December 2026, before publication.** After the third blind read:
  section 1 (three questions: taught, accepted, used), section 2 (the
  table's heading), section 3 (statements tried with each school's
  writers; joint positions asked separately), and the leans in 4.3, 4.4
  and 4.7 (catalogs; survey wording; codes other than E12).
