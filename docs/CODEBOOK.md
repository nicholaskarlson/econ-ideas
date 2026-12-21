# The codebook

A codebook is the set of rules for deciding what counts as what. Every
count in this project rests on it, so it is published, open to
objection, and changed only in the open.

## Statements

Each school is recognized by agreement with a few statements, in
`data/codebook.csv`. Each row has:

| Column | What |
| --- | --- |
| `id` | A short label, never reused (PB1, FB2, ...) |
| `school` | The school, as the series names it |
| `statement` | The statement, in plain words |
| `check_against` | The school's own work the statement must be checked against |
| `status` | `draft`, `checked` or `final` |

Two control statements (`C1`, `C2`) are ones the series expects readers
of every school to accept. They test the method: if a measure finds wide
disagreement on them, the measure, or the control, is suspect. (An
earlier draft of `C2`, "Banks are fragile", was withdrawn before
publication: free banking disputes that banks are fragile by nature.)

Agreement with a statement is not adherence to a school. Counts report
agreement with each statement as worded; no person, course or model is
labelled an adherent.

## How a statement becomes final

1. **Draft.** Written from the series' own summary of the school, as
   revised after the course guide's second blind read. Every statement
   in version 0.1 is a draft.
2. **Checked.** Matched to a page of a work by the school's own writers,
   with the page recorded in `check_against`. Works of 1930 or earlier
   may be quoted; later works are paraphrased.
3. **Final.** Open for comment for at least 30 days in the Discussions
   section "Describe your school", with every objection answered in the
   discussion. A statement that the school's readers show their school
   would not recognize as its own is rewritten, and the clock starts
   again. Disagreements about wording are published, since no one
   statement can win every defender's assent.

A statement that cannot be made acceptable to the school's readers is
left out, and the reason is recorded. No school is measured with a
statement its readers have rejected.

## Terms

For counting pages, courses and mentions, each school has a short list
of terms: its name and the names its own writers use for its central
ideas. Version 0.1:

| School | Terms (draft) |
| --- | --- |
| Public backstop | lender of last resort; deposit insurance; Bagehot's rule |
| Free banking and private order | free banking; clearinghouse; competitive note issue |
| Monetarist | monetarism; monetarist; quantity theory of money; money growth rule |
| Keynesian | Keynesian; aggregate demand management; fiscal stimulus |
| Austrian | Austrian economics; Austrian business cycle theory |
| Public choice | public choice; regulatory capture; rent seeking |
| Modern Monetary Theory | Modern Monetary Theory; Modern Money Theory; MMT; functional finance |

A term can belong to more than one school, and many uses of a term are
criticism, not agreement. Counts of terms measure attention only.

## Proposing a change

Start a discussion in "Describe your school" (for wording) or
"Corrections" (for an error), and give the source for any claim of fact.
A change is made in the file only after the discussion, and the
discussion is linked from the commit that makes it.
