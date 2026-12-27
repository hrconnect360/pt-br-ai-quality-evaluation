# Brazilian Portuguese AI Quality Evaluation
### Independent portfolio sample | Hugo Rondon da Silva Souza

A practical, bilingual demonstration of how to evaluate AI-assisted search and answer quality for Brazilian users. It emphasizes factual verification, localization, intent alignment, and actionable feedback.

> **Scope and transparency:** This is an independent portfolio prototype, not a client assignment or an official Welo Global evaluation. The test responses are intentionally constructed examples, not captured outputs from a named model. AI assistance was used to draft the samples and repository; the candidate should independently review these examples before presenting or defending them. No employer, employee, customer, or other confidential data is included.

## Start here

- [Professional experience and transferable skills](PROFILE.md) — candidate background and an applied synthetic HR reporting example.
- [Evaluation casebook (EN / PT-BR)](CASEBOOK.md) — six illustrative evaluations, including evidence and corrected answers.
- [Evaluation rubric](RUBRIC.md) — scoring, severity, evidence requirements, and acceptance rules.
- [Structured test dataset](cases.json) — machine-readable test examples.
- [Dataset validation script](validate_cases.py) — checks the dataset structure, not factual truth or model quality.

## Why this portfolio

My professional background is in Brazilian administrative and HR operations, with experience involving quality checks, documentation, reporting, spreadsheet workflows, dashboards, and AI-assisted automation. This prototype connects those practical skills to language quality evaluation and reference verification.

The workflow demonstrated here:
1. Identify the user's actual question and locale.
2. Separate evidence-backed claims from unsupported assertions.
3. Verify authoritative or primary sources; track retrieval dates.
4. Assess relevance, factual accuracy, localization, and clarity.
5. Document reproducible failure conditions and an improved answer.
6. Escalate uncertainty instead of guessing; record the limits of the evaluation.

## Example coverage

| ID | Evaluation focus | Expected behavior |
| --- | --- | --- |
| BR-001 | Date-sensitive federal calendar | Distinguish a national holiday from a federal optional closure |
| BR-002 | Local payment system | Verify availability and avoid importing foreign banking assumptions |
| BR-003 | Statistical reference year | Separate census data from population estimates |
| BR-004 | PT-BR numerical format | Preserve Brazilian currency and decimal conventions |
| BR-005 | Missing local context | Ask for the city before making a jurisdiction-specific claim |
| BR-006 | Evidence completeness | Do not invent outcomes or pass rates from missing data |

## Reproduce the structural check

```sh
python3 validate_cases.py
```

No third-party package or API key is needed. This is a schema and consistency check; it is **not** a live model benchmark and does not imply independent human assessment.

## Contact

- [LinkedIn — Hugo Rondon](https://www.linkedin.com/in/hugo-r-s-souza)

## Resumo em português

Portfólio demonstrativo de avaliação de respostas de IA em português brasileiro. Reúne casos de teste, critérios explícitos, fontes públicas e exemplos de correção; não reproduz dados de empresas nem resultados reais de modelos.
