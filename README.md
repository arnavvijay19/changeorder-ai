# ChangeOrder AI

A local-first, provider-agnostic AI copilot for small renovation and specialty-trade contractors.

It turns a vague client change request plus an original scope into:
- a neutral, customer-ready change-order draft;
- assumptions and missing facts that must be confirmed;
- a field checklist for the estimator;
- a safe approval state — it never invents price, schedule, or approval.

This is an experiment, not a deployed product. The commercial thesis is that change orders are revenue-sensitive, documented poorly in small contractor teams, and small enough to wedge into existing workflows without replacing a field-service system.

## Run

```bash
python run.py --scope examples/original_scope.txt --request examples/client_request.txt
```

Optional: `--client "Maya Chen" --project "Kitchen remodel" --trade electrical`

The default generator is deterministic and offline. It produces an auditable draft now. A later adapter can put an LLM behind the same `generate_change_order` interface, but the safety gates stay local.

## Test

```bash
python -B -m unittest discover -s tests -v
```

## Why this, not another generic AI app

This is a money-flow artifact: it gives a contractor a structured record before labor/materials are committed. It is not a chatbot, CRM replacement, or generic document summarizer. The initial paid pilot is a service-backed product: import a contractor's proposal template and train the workflow on 10 real historical change orders. Target price: $500 setup + $149/month for a 1–5 person specialty contractor, conditional on proving it prevents one missed/unapproved change.

See `PILOT.md` for the actual pilot offer and disqualifiers.
