# Candidate scoring

Judge rubric, in order: (1) single line about deploying code on a Friday,
(2) humor, (3) originality, (4) recognisability, (5) concision within 140 chars.
Stock angles avoided: "never deploy on Friday", "see you Monday", generic
weekend-ruined / rollback / on-call lines.

Scores are /10 for criteria 2-5; criterion 1 is pass/fail.

| # | Candidate | Chars | 1 Topic | 2 Humor | 3 Originality | 4 Recognisable | 5 Concision | Total |
|---|---|---:|---|---:|---:|---:|---:|---:|
| 1 | My therapist says I fear commitment, so naturally I deployed Friday and now spend every weekend with production. | 112 | pass | 9 | 9 | 8 | 8 | 34 |
| 2 | I pushed Friday at five; by 5:01, 'quick fix' had unionized and demanded my whole weekend. | 90 | pass | 8 | 9 | 8 | 9 | 34 |
| 3 | Deployed Friday 16:59: the release notes say 'minor fixes', my calendar says 'hostage negotiation'. | 99 | pass | 8 | 8 | 9 | 8 | 33 |
| 4 | My Friday deploy passed every test except the one where I get to have a weekend. | 80 | pass | 7 | 6 | 10 | 10 | 33 |
| 5 | I deployed on Friday at 4:59; production called it a release, my weekend called it a kidnapping. | 96 | pass | 8 | 8 | 9 | 9 | 34 |
| 6 | A Friday deploy is just scheduling your Saturday hangover with a pager instead of tequila. | 90 | pass | 7 | 7 | 8 | 9 | 31 |
| 7 | Deployed on Friday; production is stable, but my group chat just got promoted to incident commander. | 100 | pass | 7 | 8 | 8 | 8 | 31 |

## Decision

Candidates 1, 2 and 5 tie on total. The rubric weighs humor first, so
candidate 1 wins: the commitment-phobia setup reverses into spending every
weekend with production, a fresh angle on the familiar Friday-deploy pain,
and it lands in one clean sentence at 112/140 characters.
