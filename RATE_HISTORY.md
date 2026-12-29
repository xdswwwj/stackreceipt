# Comparing two StackReceipt price records

The top-level `verified_date` is the date of the ledger baseline. A site rebuild,
an article edit or a check of one model leaves that date alone. Advance it only
after reviewing the full ledger, including its non-model sections.

For a single model, check its `source_url`, update that row in `llm_apis` and
record `model_checked_on` as `YYYY-MM-DD`. That date records when the source
was checked. A vendor's price change may have taken effect on a different day.
An empty field means there is no separate model check on record.

The December 18, 2026 baseline is preserved in [the original JSON](https://github.com/xdswwwj/stackreceipt/blob/3ce014368380fda254c1ef4804775f751bcd6f3f/config/pricing-2026.json).
The 12 model rows are identical in revisions `38893f6`, `4f8bb1e` and `3ce0143`.
None has an individual check date.

Compare [the archived CSV](config/model-rates-2026-12-18.csv) with the
current CSV from the dataset page by matching rows on the stable model
key, `id`. The three price columns are USD per million tokens. Batch
discounts are fractions. Ignore `model_checked_on` when comparing prices alone.
For older receipts, keep the original JSON revision with the receipt.
The current pricing file can change after the receipt was generated.
