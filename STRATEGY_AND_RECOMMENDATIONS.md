# Strategy And Recommendations

## Automation Selection

Automated UI test:

- `test_user_can_place_single_bet_successfully`
- Covers TC-001 critical user journey.
- Validates the core money-impacting flow through the real browser: match selection, bet slip, stake entry, payout display, place bet, success receipt, and balance change.

Automated API test:

- `test_api_rejects_stake_outside_allowed_range`
- Parametrized by stake boundary values:
  - `0.99` below the `1.00` minimum.
  - `100.01` above the `100.00` maximum.
- Covers high-risk validation from TC-003 through the backend contract.
- Chosen instead of another successful place-bet API test to avoid duplicating the UI happy path and to prove direct API boundary validation coverage.

This gives better risk coverage with two automated test functions:

- UI proves the real user journey works end to end.
- API proves critical stake boundary rules are enforced at the service boundary.

## Manual Or Exploratory Only

The following areas should stay manual or exploratory for this scoped submission:

- Error modal retry behavior, because failure simulation is not directly exposed by the product and may require network stubbing.
- Date and odds filters, because they are important but lower priority than the core bet placement and stake validation risks.
- Duplicate/concurrent bet behavior, because it needs controlled timing or backend support to reproduce reliably.
- Visual polish, layout, and copy review, because these are faster and more meaningful as exploratory checks for this small assignment.

## Scaling Recommendations

1. Add CI/CD with split jobs.

Run API tests on every pull request. Run UI smoke tests on pull request and full UI regression on schedule or before release.

2. Improve test data strategy.

Use dedicated test user IDs per test run, reset balance through API fixtures, and avoid sharing state across parallel workers.

3. Strengthen testability of the frontend.

Add stable `data-testid` attributes for match cards, odds buttons, bet slip fields, and modals. This reduces XPath dependency and makes UI automation more resilient.

4. Add reporting only after the core framework is stable.

Allure or HTML reports can be useful later, but the current priority is clean structure, deterministic setup, and readable failures.

## Known Specification Clarification

The feature materials contain an inconsistency around minimum stake:

- Business rules and UI copy say `EUR 1.00`.
- One extracted validation table line mentioned `EUR 1.01`.

The framework assumes `EUR 1.00` is the expected minimum because it is supported by the business rules, UI copy, and test plan.

The maximum stake is treated as `EUR 100.00`, so `EUR 100.01` is expected to be rejected.
