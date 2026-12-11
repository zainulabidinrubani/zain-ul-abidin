# Certificates

Put the certificate PDFs (or PNG/JPG scans) in this folder.

## How to show a real file on the site

Open `index.html`, find the `certs` list in the script, and add the `file` value:

```js
{ title:"RAG Engineering: Build AI That Knows Your Data",
  issuer:"BeyondTahir Academy", short:"BTA", cat:"RAG",
  date:"Oct 28, 2026", id:"BTA-2026-62F835",
  verify:"https://academy.beyondtahir.com/verify/BTA-2026-62F835",
  file:"certificates/rag-engineering-beyondtahir.pdf" }
```

A **View PDF** link then appears on that card. The `verify` field works the same
way for an online verification page.

### Show a scan or image on the card

Add `img:"certificates/<name>.png"` to the entry. A PNG or JPG scan of the
certificate then fills the preview box at the top of the card. Without `img`,
the card draws a paper-style preview from the card data (issuer, date, ID).

## Order on the site

AI first, then RAG, then the tools around the work.

| # | Certificate | Issuer | Date | ID | Check |
|---|---|---|---|---|---|
| 1 | AI Engineering | PNY Trainings | 2026 | — | — |
| 2 | Introduction to Generative AI | BeyondTahir Academy | Oct 28, 2026 | BTA-2026-751FE4 | https://academy.beyondtahir.com/verify/BTA-2026-751FE4 |
| 3 | Certification in Prompt Engineering (BTA-CPE) | BeyondTahir Academy · IBM | Nov 2, 2026 | BTA-CPE | — |
| 4 | Artificial Intelligence Using Python | DigiSkills Training Program | Nov 18, 2026 | 2GXCXSYMK | https://digiskills.pk/verify |
| 5 | RAG Engineering: Build AI That Knows Your Data | BeyondTahir Academy | Oct 28, 2026 | BTA-2026-62F835 | https://academy.beyondtahir.com/verify/BTA-2026-62F835 |
| 6 | Introduction to JIRA | Virtual University · Simplilearn | Nov 16, 2026 | 11041417 | — |
| 7 | Agile Project Management Using JIRA | Virtual University · Simplilearn | Nov 17, 2026 | 11046763 | — |
| 8 | C++ Essentials 1 | Cisco Networking Academy | May 20, 2025 | bc240415072 | — |

## File names to use

Save the PDFs with these names, then add the `file` value to each card:

| Certificate | File name |
|---|---|
| Introduction to JIRA | `certificates/introduction-to-jira.pdf` |
| Agile Project Management Using JIRA | `certificates/agile-jira.pdf` |
| C++ Essentials 1 | `certificates/cpp-essentials-1-cisco.pdf` |
| Artificial Intelligence Using Python | `certificates/ai-using-python-digiskills.pdf` |
| Introduction to Generative AI | `certificates/intro-generative-ai.pdf` |
| RAG Engineering | `certificates/rag-engineering.pdf` |
| Prompt Engineering (BTA-CPE) | `certificates/prompt-engineering.pdf` |
| AI Engineering (PNY Trainings) | `certificates/ai-engineering-pny.pdf` |
