# Certificates

The site reads this folder. Each card in `index.html` has two fields:

- `img` — the preview picture shown on the card (`certificates/preview/*.jpg`)
- `file` — the original PDF or PNG, opened by the "View original" link

## Order on the site

AI first, then RAG, then the tools around the work.

| # | Certificate | Issuer | Date | ID | Original file | Card preview |
|---|---|---|---|---|---|---|
| 1 | AI Engineering | PNY Trainings | 2026 | — | **missing** | drawn placeholder |
| 2 | Generative AI Mastermind | Outskill | — | — | `Zain_Ul_Abidin_Certificate.pdf` | `preview/genai-mastermind-outskill.jpg` |
| 3 | Introduction to Generative AI | BeyondTahir Academy | Oct 28, 2026 | BTA-2026-751FE4 | `certificate-BTA-2026-751FE4.png` | `preview/genai-bta-751fe4.jpg` |
| 4 | Certification in Prompt Engineering (BTA-CPE) | BeyondTahir Academy · IBM | Nov 2, 2026 | BTA-CPE | `certificate-BTA-2026-EB69EC.png` | `preview/prompt-bta-cpe.jpg` |
| 5 | Artificial Intelligence Using Python | DigiSkills | Nov 18, 2026 | 2GXCXSYMK | `DSTP_Certificate_ 2GXCXSYMK.pdf` | `preview/ai-python-dstp.jpg` |
| 6 | RAG Engineering: Build AI That Knows Your Data | BeyondTahir Academy | Oct 28, 2026 | BTA-2026-62F835 | `certificate-BTA-2026-62F835.png` | `preview/rag-bta-62f835.jpg` |
| 7 | Introduction to JIRA | Virtual University · Simplilearn | Nov 16, 2026 | 11041417 | `11041417_11389491_1794846389570.pdf` | `preview/jira-intro.jpg` |
| 8 | Agile Project Management Using JIRA | Virtual University · Simplilearn | Nov 17, 2026 | 11046763 | `11046763_11389491_1794948423082.pdf` | `preview/jira-agile.jpg` |
| 9 | C++ Essentials 1 | Cisco Networking Academy | May 20, 2025 | bc240415072 | `certificate_bc240415072.pdf` | `preview/cpp-cisco.jpg` |

## Still missing

- **PNY Trainings — AI Engineering.** The card is on the site, but there is no file yet, so it shows a drawn placeholder. Add the PDF here and set `file` and `img` on that card.
- **Outskill — Generative AI Mastermind.** No date and no ID are printed on the certificate. The card hides both rows.

## Add a new certificate

1. Put the PDF or PNG in this folder.
2. Make the preview: `/tmp/pdfenv/bin/python cv/make_cert_previews.py` (add the file to `SOURCES` in that script first).
3. Add one object to the `certs` array in `index.html` with `title`, `issuer`, `short`, `cat`, `date`, `id`, `verify`, `file` and `img`.

## Verify links

- BeyondTahir Academy: `https://academy.beyondtahir.com/verify/<ID>`
- DigiSkills: `https://digiskills.pk/verify`
