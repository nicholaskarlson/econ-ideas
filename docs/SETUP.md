# Setting up the repository (for the maintainer)

These steps are done once, on GitHub, by the owner. Files cannot do them.

## 1. Create the repository (private until launch)

From WSL, in `~/projects`, after unzipping the starter zip there:

```sh
cd ~/projects/econ-ideas
git init -b main
git add -A
git commit -m "econ-ideas v0.1: the measurement plan, codebook and data (no counts)"
gh repo create nicholaskarlson/econ-ideas --private --source=. --push \
  --description "How widely each school of economic thought is taught and held in the US: plan, codebook, data, discussion"
gh repo edit nicholaskarlson/econ-ideas --enable-discussions --enable-issues --enable-wiki=false
```

## 2. Labels used by the forms

```sh
for l in correction evidence school-wording error; do gh label create "$l" -R nicholaskarlson/econ-ideas 2>/dev/null || true; done
```

## 3. Discussion categories (web only)

On github.com, open the repository, then **Discussions**, then the pencil
icon next to **Categories**. Keep **Announcements** (only maintainers can
start one) and **General**. Add three, as "Open-ended discussion" format:

| Name | Slug GitHub makes | Description |
| --- | --- | --- |
| Corrections | `corrections` | A figure, source or statement that is wrong |
| Evidence and replications | `evidence-and-replications` | Your own counts, a better source, a missing measure |
| Describe your school | `describe-your-school` | Wording for a school's statements that its defenders would recognize as theirs |

The form files in `.github/DISCUSSION_TEMPLATE/` are named for these
slugs; if GitHub makes a different slug, rename the file to match.
Delete or keep **Ideas**, **Polls**, **Q&A** and **Show and tell** as you
prefer.

Then pin a first post in Announcements: a short welcome that links
`README.md`, `docs/WHY_GITHUB.md` and `CODE_OF_CONDUCT.md`.

## 4. On launch day (with the guide's v1.0)

1. Make both repositories public:
   `gh repo edit nicholaskarlson/econ-ideas --visibility public --accept-visibility-change-consequences`
   (and the same for the guide's repository, renamed as planned).
2. On zenodo.org, under GitHub, switch on this repository, then make a
   release on GitHub (`v0.1`). Zenodo archives it with a DOI and, through
   `.zenodo.json`, asks to add it to the NEKpress Research community.
3. Put the concept DOI in `CITATION.cff`.
4. Publish the website page that explains the discussion (the draft is
   `docs/DISCUSS_PAGE.md`).
