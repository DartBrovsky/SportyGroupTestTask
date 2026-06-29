# Test Plan - Single Bet Placement

> This document is test Plan for functionality →  **Single Bet Placement** feature and can be used as main high-level document with related test cases for feature 
> overview and testing. 

---

## 1. Document Information

| Field | Value                                   |
|---|-----------------------------------------|
| Document Title | Test Plan — Single Bet Placement        |
| Feature Name | Single Bet Placement                    |
| Platform | Desktop Web Application                 |
| Sport | Soccer / Football                       |
| Event Type | Bets for Upcoming / Pre-match events only |
| Bet Type | Single Bet only                         |
| Test Plan Owner | `Serhii Stabrovskyi`                    |
| Date | `2026-06-27`                            |
| Version | `v1.0`                                  |
| Status | PREPARED                                |

---

## 2. Feature Overview

Users can place a single bet on a football match outcome using one of three available selections:

- `1` — Home team win
- `X` — Draw
- `2` — Away team win

The user selects odds, enters a stake, reviews the bet slip, places the bet, and receives either a success receipt or an error modal.
He is able to filter inclusively events by date(date range) and odds range. Right-side bet slip indicates active selection and bet at a time. User is able to 
make a bet clicking on Bet submitting button.

---

## 3. Test Types

| Test Type | Included? | Notes                                                                        |
|---|---:|------------------------------------------------------------------------------|
| Functional UI Testing | Yes | Validate the main user flow and UI behavior                                  |
| End-to-End Testing | Yes | Validate successful bet placement from match list to receipt                 || Exploratory Testing | Yes | Quick checks around bet slip, modals, balance, retry behavior |
| Regression Testing | Optional | Recommended after fixes or new changes. Could be applicable by this document |
| Mobile Testing | No | Out of scope according to the feature specification                          |
| Live Betting Testing | No | Out of scope according to the feature specification                          |
| Multi-bet / Accumulator Testing | No | Out of scope according to the feature specification                          |

---

## 4. Scope

### 4.1 In Scope

- Past/Upcoming football matches list display
- Match details: home team, away team, kickoff date/time, odds buttons
- Single outcome selection: `HOME`, `DRAW`, `AWAY`
- Bet slip behavior with one active selection
- Stake input validation
- Balance display and balance deduction after successful bet placement
- Potential payout calculation: `stake × odds`
- Successful bet receipt modal
- Error modal behavior, including `Rebet`, `Close`, and top-right `X`
- Date filter: single day and inclusive date range
- Odds filter: inclusive min/max range and invalid range feedback

### 4.2 Out of Scope

- Live betting
- Multi-bets / accumulators
- Sports other than football/soccer
- Mobile-specific UX requirements
- Localization and multi-currency support beyond EUR

---

## 5. Test Environment

| Item | Value |
|---|---|
| Application URL | `https://qae-assignment-tau.vercel.app/?user-id=<your-user-id>` |
| Browser | Latest Desktop Chrome |
| API Docs | `/api/docs` |
| OpenAPI JSON | `/api/docs?format=json` |
| Required Header | `x-user-id: <string>` |
| Initial Balance | `€125.50` |
| Currency | `EUR (€)` |

---

## 6. Test Data

| Data Item | Value / Example | Notes                                      |
|---|---|--------------------------------------------|
| User ID | `<your-user-id>` | Required for UI query param and API header |
| Valid Stake — Minimum | `1.00` | Minimum stake per bet                      |
| Valid Stake — Maximum | `100.00` | Maximum stake per bet                      |
| Invalid Stake — Below Minimum | `0.99`, `0`, `-1` | Should be rejected                         |
| Invalid Stake — Above Maximum | `100.01`, `150` | Should be rejected                         |
| Invalid Stake — Precision | `10.999` | More than 2 decimals should be rejected    |
| Invalid Stake — Non-numeric | `abc`, `10abc`, empty value | Should be rejected                         |
| Valid Selection | `HOME`, `DRAW`, `AWAY` | API values, Invalid should be rejected     |
| Valid Match ID | `<existing match id from /api/matches>` | Required for place bet                     |
| Invalid Match ID | `unknown-match-id` | Should be rejected                         |

---

## 7. Risks and Prioritization Approach

Testing is prioritized by business impact and probability of failure.

| Priority | Meaning                                                                                                                            |
|---|------------------------------------------------------------------------------------------------------------------------------------|
| Critical | Main revenue or money-impacting flow is broken. The highes bussines value.                                                         |
| High | Important user flow or validation rule is broken. Has high/mid high bussines value.                                                |
| Medium | Feature works, but important UX or edge case issue exists. Can include some negative validations without high critical rejectness. |
| Low | Minor UI/content issue or low-impact edge case.                                                                                    |

Main risks:

- User does not able to place valid single bet as main functional requirement
- User can place a bet with an invalid stake or invalid bet amount/amount precision
- Balance is deducted incorrectly or not deducted after placement
- Receipt shows values inconsistent with the selected bet
- Odds outcome calculated incorrectly based on player bet
- User can place duplicate or concurrent bets unintentionally
- User is able to make multiple bet for 1 single match event
- Filters return incorrect match lists or do not show clear validation feedback

---

## 8. Test Cases

### TC-001 — User is able to make single bet for upcoming football match event.
#### Parametrized by Match winner selection. 
#### Match Winner: Home | Draw | Away

| Field            | Value                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
|------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Priority         | Critical                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| Type             | Functional UI / E2E / Regression                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
| Risk Rationale   | This is the core business flow. If users cannot place a valid single bet or the balance/receipt is wrong, the main feature fails. Business will lose money and customers                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| Steps            | 1. Open main page via URL - `https://qae-assignment-tau.vercel.app/?user-id=<your-user-id>`. Use your user-id for authorization<br/>2. Select any desired UPCOMMING match event from suggested list<br/>3. Select bet winner option from the parametrization list.<br/> 4. Verify that in Rigth-side Bet slip section desired bet information appears<br/>5. In the stake input field section fill `10.00` bet value for staking. <br/> 6. Verify that Potential amount is calculated and `PLACE BET` button is displayed and enabled.<br/> 7. Click on `PLACE BET` button to confirm your staking<br/> 8. Verify betting result pop-up window appears with proper info and your balance recalculated successfully.<br/> 9. Click on `Close` button to close modal and verify your balance after bet.                                                                                                                                                                                                                                                                                                                                                                                                                         |
| Expected results | 1. For right-side section after clicking on bet odd section user see proper data info regarding selected match. Stake and match payout should be as `€0.00` with disabled `PLACE BET` button. <br/>2. After inputting bet staking amount, for ex. `€ 10.00` - total stake amount should be as well `€ 10.00`/ potential payout should be calculates as stake * odd - for ex. if your odd for HOME match win result is `2.15` and bet is `10.00` so potential payout should be `€21.50`. `PLACE BET` button should be displayed and become enabled.<br/> 3. After clicking on `PLACE BET` button `Bet Placed Successfully` modal window should appear. It will contain Bet ID value, your proper selected for bet Match info, your actual stake value `€10.00` and current odd value `2.15`, potential payout section with correct calculated amount `€21.50`. In the bottom you will see betting time and enabled `Close` button.<br/> 4. After closing modal - it should disappear from the screen. Your balance should be automatically recalculated after bet done successfully. For ex. if our initial balance was `€125.5` and bet was `€10.00` - so balance should become `Actual balance - bet = new balace` `€115.50` |

---

### TC-002 — User is not able to make bet for PAST match event status.

| Field            | Value                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
|------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Priority         | Critical                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| Type             | Functional UI / E2E / Regression                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| Risk Rationale   | This is the one of the main business functional requirements related to core feature. User can waste money for match event that has been held already and will not payout in this case. Business will lose money and customers.                                                                                                                                                                                                                                                                                                                                                                  |
| Steps            | 1. Open main page via URL - `https://qae-assignment-tau.vercel.app/?user-id=<your-user-id>`. Use your user-id for authorization<br/>2. Select any PAST match event from suggested list<br/>3. Select bet winner option from the parametrization list.<br/> 4. Verify that in Rigth-side Bet slip section desired bet information appears<br/>5. In the stake input field section fill `10.00` bet value for staking. <br/> 6. Verify that Potential amount is calculated and `PLACE BET` button is displayed and enabled.<br/> 7. Click `PLACE BET` button to create bet for PAST match event.   |
| Expected results | 1. For past bet case after clicking on `PLACE BET` should ERROR pop-up window appear with error message description that bet could not be set for match event that in PAST status.<br/> 2. User should not be able to place bets for PAST match event. <br/> 3. User balance should not be changed after invalid betting case.                                                                                                                                                                                                                                                                   |

---

### TC-003 — User is not able to make single bet for extending stake limits.
#### Parametrized by boundary values of min and max limit of stake amount. 
#### Stake limit amount boundary: `0.99` | `100.01`

| Field            | Value                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
|------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Priority         | High                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
| Type             | Functional UI / E2E / Regression                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| Risk Rationale   | This is the one of the main business functional requirements related to core feature. If user fill less than lowest limit either more than highest limit it can cause failures or incorrect behavior in main calculations of application.                                                                                                                                                                                                                                                                         |
| Steps            | 1. Open main page via URL - `https://qae-assignment-tau.vercel.app/?user-id=<your-user-id>`. Use your user-id for authorization<br/>2. Select any desired UPCOMMING match event from suggested list<br/>3. Select bet winner option on your own choise(1, x, 2).<br/> 4. Verify that in Rigth-side Bet slip section desired bet information appears<br/>5. In the stake input field section fill bet amount from parametrize fields(`0.99`, `100.01`). <br/> 6. Validate error message and application behaviour. |
| Expected results | 1. For right-side section after clicking on bet odd section user see proper data info regarding selected match. Stake and match payout should be as `€0.00` with disabled `PLACE BET` button. <br/>2. User should see error highlighed message for invalid boundary input: Message example - if lower - `Minimum stake is €1.00`, else if higher - `Maximum stake is €100.00`. <br/> 3. `PLACE BET` button should be disabled for clicking. User is not able to place his bet.                                    |

---

### TC-004 — User is not able to make a bet with stake amount with invalid precision value.

| Field            | Value                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
|------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Priority         | High                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| Type             | Functional UI / E2E / Regression                                                                                                                                                                                                                                                                                                                                                                                                                            |
| Risk Rationale   | This is the one of the main business functional requirements related to core feature. If user fill stake value with invalid precision amount it can cause failures or incorrect behavior in main calculations of application.                                                                                                                                                                                                                               |
| Steps            | 1. Open main page via URL - `https://qae-assignment-tau.vercel.app/?user-id=<your-user-id>`. Use your user-id for authorization<br/>2. Select any desired UPCOMMING match event from suggested list<br/>3. Select bet winner option on your own choise(1, x, 2).<br/> 4. Verify that in Rigth-side Bet slip section desired bet information appears<br/>5. In the stake input field section try to fill bet amount with invalid stake precision - `10.001`. |
| Expected results | 1. For right-side section after clicking on bet odd section user see proper data info regarding selected match. Stake and match payout should be as `€0.00` with disabled `PLACE BET` button. <br/>2. While trying fill stake amount with invalid precision - user is not able to do that. Input field does not allow such case. <br/> 3. User is not able to place his bet with invalid precision value.                                                   |

---

### TC-005 — User is not able to make multiple bets for the same match event.

| Field            | Value                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
|------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Priority         | High                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
| Type             | Functional UI / E2E / Regression                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| Risk Rationale   | This is the one of the main business functional requirements related to core feature. Is out of scope. If user do more that single bet for the same match event it can cause failures or incorrect behavior in main calculations of application.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| Steps            | 1. Open main page via URL - `https://qae-assignment-tau.vercel.app/?user-id=<your-user-id>`. Use your user-id for authorization<br/>2. Select any desired UPCOMMING match event from suggested list<br/>3. Select bet winner option from the parametrization list.<br/> 4. Verify that in Rigth-side Bet slip section desired bet information appears<br/>5. In the stake input field section fill `10.00` bet value for staking. <br/> 6. Verify that Potential amount is calculated and `PLACE BET` button is displayed and enabled.<br/> 7. Click on `PLACE BET` button to confirm your staking<br/> 8. Verify betting result pop-up window appears with proper info and your balance recalculated successfully.<br/> 9. Click on `Close` button to close modal and verify your balance after bet.<br/> 10. Do the same steps for make new bet for the same match event. <br/> 11. Try to click `PLACE BET` button to create additional bet for match event. |
| Expected results | 1. For additional bet case after clicking on `PLACE BET` should ERROR pop-up window appear with error message description that bet could not be set more than 1 time for 1 same match event.<br/> 2. As feature out of scope - User should not be able to place multiple bets for one single match event. <br/> 3. User balance should not be changed after invalid betting case.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |

---

### TC-006 — User is able to filter available match events by date range.

| Field            | Value                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
|------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Priority         | Medium                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| Type             | Functional UI / E2E / Regression                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| Risk Rationale   | This functionality helps user to find proper desired matches in easier way. Does not related to main business feature requirement and not block betting itself. Invalid behaviour can cause misunderstanding for user and make a wrong decision. Anyway without this user still able to verify bet and stake.                                                                                                                                                                                              |
| Steps            | 1. Open main page via URL - `https://qae-assignment-tau.vercel.app/?user-id=<your-user-id>`. Use your user-id for authorization<br/>2. Click on `Date` filter field and wait for calendar filtering will be visible.<br/> 3. Select first and last date of current month by clicking on correcsponding date buttons. <br/>4. Click on `Apply` filtering button and wait until calendar filter section will disappear. <br/> 5. Verify that match events were filtered.                                     |
| Expected results | 1. Date filtering section should contain proper information regarding date, month and year, all neccessary buttons and fileds. <br/>2. After clicking on `Apply` button list of matches on the main page should be filtered and updated. <br/>3. If user filter match events from ther first date of current month till the last date of current month - user should see in the matches list events only for current month range inclusively. So if it is June - matches only for June without any others. |

---

## 9. Definition of Ready (DoR)

A feature is ready for testing when:

- Feature specification is available and reviewed.
- In-scope and out-of-scope items are clear.
- Business rules are documented, including stake limits, odds limits, currency, and bet type.
- UI validation requirements are defined.
- API contracts and Swagger/OpenAPI documentation are available.
- Test environment is accessible.
- Test user strategy is defined via `user-id` / `x-user-id`.
- Test data requirements are known, including matches, balance, valid and invalid stakes.
- Expected success and failure states are defined.
- Known limitations or mocked behavior are documented.

---

## 10. Definition of Done (DoD)

Testing can be considered done when:

- Test plan is reviewed and ready for submission.
- All main test scenarios are documented.
- Every scenario is executed while proper Test Execution session.
- Happy path, negative validation, and boundary cases are covered.
- All found defects are documented with severity, steps, expected vs actual result, business impact, and evidence.
- Critical and High defects are either fixed, retested, or explicitly accepted as known risks with documented item.
- API validation coverage is completed for the highest-risk rules.
- Automation candidates are identified.
- Test results are attached or linked.

---
