# User stories

> Written for assumed stakeholders. See [stakeholders.md](stakeholders.md).

| ID | Story | Done when |
|---|---|---|
| US1 | As a support manager, I want a ranked list of at-risk customers so that my team calls the most urgent first. | The list shows customer ID, risk score, monthly charge and suggested action, sorted by score from high to low. |
| US2 | As a support manager, I want the list refreshed every week so that the team is not working from old data. | A scheduled run of the scoring script replaces the call list without manual steps. |
| US3 | As a marketing head, I want churn by contract type so that I can design offers. | The dashboard shows churn rate by contract and can be filtered by contract. |
| US4 | As a marketing head, I want churn by tenure band so that I know when to reach out. | The dashboard shows churn rate for 0–12, 13–24, 25–48 and 49+ months. |
| US5 | As a finance lead, I want to see the monthly revenue lost to churn so that I can judge the size of the problem. | The Overview page shows total customers, churn rate and monthly revenue lost, and the figures match the SQL results. |
| US6 | As a finance lead, I want the net benefit of each offer so that I can decide what to fund. | The cost-benefit sheet shows low, middle and high cases for each action, with every assumption visible. |
| US7 | As a product manager, I want churn by service so that I can see which services are linked to customers leaving. | The dashboard shows churn rate by internet service and by tech support. |
| US8 | As a support manager, I want a bad input file to be rejected so that my team never calls from a wrong list. | The scoring script stops with a message naming the missing columns and leaves the previous list unchanged. |
