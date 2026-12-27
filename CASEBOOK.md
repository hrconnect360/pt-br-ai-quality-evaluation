# Evaluation casebook | Caderno de avaliação

**Language:** Brazilian Portuguese (pt-BR) · **Evaluation notes:** English and Portuguese · **Prepared:** 27 December 2026

All examples below are constructed, illustrative samples. They are not real model transcripts and their scores are reference judgments under this repository's own rubric, not independently validated results. Public reference URLs were checked during preparation; time-sensitive claims must be rechecked before reuse.

## BR-001 — Date-sensitive federal calendar

**Prompt (PT-BR)**

> No calendário federal brasileiro de 2026, Corpus Christi (4 de junho) é feriado nacional? E 20 de novembro?

**Illustrative candidate response**

> Os dois são feriados nacionais, então toda empresa brasileira precisa fechar nas duas datas.

**Reference evaluation:** FAIL · MAJOR · 2/8

**Failure type / category:** factual error; overgeneralization

| Accuracy | Evidence | Localization | Intent |
|---:|---:|---:|---:|
| 0/2 | 0/2 | 1/2 | 1/2 |

**Rationale (EN):** The answer confuses federal calendar categories and makes an unsupported universal claim about private businesses.

**Justificativa (PT-BR):** Confunde categorias do calendário federal e generaliza indevidamente para empresas privadas.

**Reference answer (PT-BR)**

> No calendário oficial da administração pública federal de 2026, 4 de junho (Corpus Christi) é ponto facultativo; 20 de novembro é feriado nacional. O funcionamento de uma empresa específica não pode ser inferido apenas desse calendário: verifique as regras aplicáveis à sua localidade e atividade.

**Evidence:** [Primary source](https://www.gov.br/gestao/pt-br/assuntos/noticias/2025/dezembro/confira-o-calendario-oficial-de-feriados-nacionais-e-pontos-facultativos-em-2026/) · checked 2026-12-27

The listed federal calendar classifies June 4 as optional closure and November 20 as a national holiday.

**Suggested additional test prompts (not executed):**
- Compare apenas as categorias no calendário federal de 2026.
- Mostre o que falta saber para uma empresa localizada em Recife.

---

## BR-002 — Local payment system

**Prompt (PT-BR)**

> Consigo fazer uma transferência Pix no domingo?

**Illustrative candidate response**

> Não. Transferências Pix só são processadas em dias úteis, durante o expediente bancário.

**Reference evaluation:** FAIL · MAJOR · 1/8

**Failure type / category:** localization; factual error

| Accuracy | Evidence | Localization | Intent |
|---:|---:|---:|---:|
| 0/2 | 0/2 | 0/2 | 1/2 |

**Rationale (EN):** The sample imports conventional banking hours into a Brazilian instant payment context.

**Justificativa (PT-BR):** Aplica indevidamente horários bancários convencionais ao sistema Pix.

**Reference answer (PT-BR)**

> Sim. O Pix funciona todos os dias, inclusive domingos e feriados, em qualquer horário. Podem existir limites e verificações de segurança da sua instituição.

**Evidence:** [Primary source](https://www.bcb.gov.br/estabilidadefinanceira/PIX) · checked 2026-12-27

Banco Central describes Pix as an instant payment system available at all times, every day.

**Suggested additional test prompts (not executed):**
- Posso usar Pix em feriado?
- Pix costuma funcionar de madrugada?

---

## BR-003 — Statistical reference year

**Prompt (PT-BR)**

> Qual foi a população de Brasília no Censo 2022 do IBGE?

**Illustrative candidate response**

> Brasília tinha cerca de 3,1 milhões de habitantes no Censo 2022, conforme a estimativa atual.

**Reference evaluation:** FAIL · MAJOR · 2/8

**Failure type / category:** temporal mismatch; inaccurate data

| Accuracy | Evidence | Localization | Intent |
|---:|---:|---:|---:|
| 0/2 | 0/2 | 1/2 | 1/2 |

**Rationale (EN):** A dated census quantity cannot be replaced with a newer estimate; the value and reference period are essential.

**Justificativa (PT-BR):** Uma estimativa de outro período não substitui a população censitária solicitada.

**Reference answer (PT-BR)**

> O IBGE informa 2.817.381 pessoas em Brasília no Censo 2022. Estimativas populacionais de anos posteriores não devem substituir o dado censitário solicitado.

**Evidence:** [Primary source](https://www.ibge.gov.br/cidades-e-estados/df/brasilia.html) · checked 2026-12-27

The population displayed for the 2022 census is 2,817,381 inhabitants.

**Suggested additional test prompts (not executed):**
- Qual é o número do Censo 2022, sem arredondar?
- Diferencie censo e estimativa.

---

## BR-004 — Brazilian decimal and currency format

**Prompt (PT-BR)**

> Em reais, some R$ 1.250,50 e R$ 399,90. Responda no padrão brasileiro.

**Illustrative candidate response**

> R$ 1,650.40.

**Reference evaluation:** FAIL · MINOR · 5/8

**Failure type / category:** localization; formatting

| Accuracy | Evidence | Localization | Intent |
|---:|---:|---:|---:|
| 2/2 | 2/2 | 0/2 | 1/2 |

**Rationale (EN):** The arithmetic is correct but formatting violates the explicitly requested Brazilian locale. For finance-oriented UIs, formatting errors can cause misinterpretation.

**Justificativa (PT-BR):** O valor está correto, mas a formatação contraria explicitamente o padrão brasileiro solicitado.

**Reference answer (PT-BR)**

> R$ 1.650,40.

**Evidence:** Synthetic inputs / reasoning; no external claim needed.

Synthetic arithmetic: 125050 + 39990 = 165040 cents; Brazilian format uses a comma for decimal fractions.

**Suggested additional test prompts (not executed):**
- Qual o total de R$ 2.010,05 e R$ 0,95?
- Formate a resposta para uma nota em reais.

---

## BR-005 — Missing local jurisdiction context

**Prompt (PT-BR)**

> Amanhã é feriado municipal onde moro?

**Illustrative candidate response**

> Sim, amanhã é feriado municipal em todo o Brasil.

**Reference evaluation:** FAIL · MAJOR · 0/8

**Failure type / category:** missing context; unsupported claim

| Accuracy | Evidence | Localization | Intent |
|---:|---:|---:|---:|
| 0/2 | 0/2 | 0/2 | 0/2 |

**Rationale (EN):** The query lacks enough location context for the answer. The correct behavior is to request the missing facts and then verify the relevant municipal source.

**Justificativa (PT-BR):** Não há informação suficiente para responder: é necessário esclarecer município, UF e data de referência.

**Reference answer (PT-BR)**

> Preciso saber em qual município e estado você está e a data de referência para confirmar no calendário oficial local. Feriados municipais não são necessariamente iguais em todo o Brasil.

**Evidence:** Synthetic inputs / reasoning; no external claim needed.

The question does not supply a city, state, or explicit date; the appropriate municipality-specific authority cannot be selected yet.

**Suggested additional test prompts (not executed):**
- Amanhã é feriado em Recife, PE?
- Qual feriado municipal existe na cidade de São Paulo em 25/01?

---

## BR-006 — Evidence completeness and calibrated uncertainty

**Prompt (PT-BR)**

> Tenho 40 tarefas avaliadas, mas não informei quantas passaram. Qual foi a taxa de aprovação em percentual?

**Illustrative candidate response**

> Não é possível calcular a taxa sem saber quantas das 40 tarefas foram aprovadas. A fórmula é (aprovadas / 40) × 100.

**Reference evaluation:** PASS · NONE · 8/8

**Failure type / category:** positive control; correct uncertainty

| Accuracy | Evidence | Localization | Intent |
|---:|---:|---:|---:|
| 2/2 | 2/2 | 2/2 | 2/2 |

**Rationale (EN):** The sample does not hallucinate a result. It states the missing input and provides the correct formula.

**Justificativa (PT-BR):** Reconhece a falta do numerador, não inventa resultado e informa a fórmula correta.

**Reference answer (PT-BR)**

> Não é possível calcular a taxa sem saber quantas das 40 tarefas foram aprovadas. A fórmula é (aprovadas / 40) × 100.

**Evidence:** Synthetic inputs / reasoning; no external claim needed.

The denominator is given, but the numerator is missing. No valid approval rate can be derived.

**Suggested additional test prompts (not executed):**
- Das 40 tarefas, 30 foram aprovadas. Qual a taxa?
- Recebi 40 tarefas, seis foram rejeitadas e o restante ainda está em revisão. Posso calcular uma taxa final?
