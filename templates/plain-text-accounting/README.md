# Plain text accounting

A year of made-up books for [plain text accounting](https://plaintextaccounting.org), with balance sheet, net worth, income statement, cash flow, spending mix, budget, register and investment cards, and three checks.

| Table | What it holds |
|---|---|
| `postings` | One row per posting, with the columns of `hledger print -O csv` |
| `prices` | Commodity prices, like hledger's `P` lines |
| `budget` | A monthly figure per expense account |
| `assertions` | Balances that should hold on a date |

## Your own books

Save the template as a workspace, then replace `postings` with your export:

```sh
hledger print -O csv > postings.csv
```

The reports expect top-level accounts named `assets`, `liabilities`, `equity`, `income` and `expenses`, dollar amounts marked `USD`, and purchases of other commodities balanced through a conversion account, as `hledger print --infer-equity` writes them. Ledger and Beancount users can use any export with the same columns.
