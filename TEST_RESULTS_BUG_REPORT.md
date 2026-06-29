# Test Results Report — Single Bet Placement

> For feature on Sports Betting QA application has been held 2 types of testing.  This report document is prepared to share with team exploratory test.  
> 1) Exploratory testing session
> 2) 3 top priority test cases execution

> This report document prepared to share bug finding results based on Testing activities results.

---

## 1. Document Information

| Field               | Value                                                            |
|---------------------|------------------------------------------------------------------|
| Document Title      | Test Results Report — Single Bet Placement                       |
| Feature Name        | Single Bet Placement                                             |
| Related Test Plan   | `Test Plan - Single Bet Placement`                               |
| QA Engineer         | `Serhii Stabrovskyi`                                             |
| Test Execution Date | `2026-06-28`                                                     |
| Application URL     | `https://qae-assignment-tau.vercel.app/?user-id=<your-user-id>`  |
| Browser             | Latest Desktop Chrome                                            |
| Test User ID        | `<your-user-id>`                                                 |
| API Docs            | `/api/docs`                                                      |
| Version / Build     | `Latest Chrome`                                                  |
| Document Status     | Ready for Review                                                 |

---

## 2. Purpose

The purpose of this document is to record the results of executing the highest-priority test scenarios for the **Single Bet Placement** feature and to document any defects found during test execution and exploratory testing.

This file should demonstrate:

- which scenarios were executed;
- which areas were checked;
- which defects were found;
- why each defect matters from a business/user perspective;
- what evidence supports each finding.

---

## 3. Source References

| Reference                          | Description                                                                                      |
|------------------------------------|--------------------------------------------------------------------------------------------------|
| `Feature_Specification`            | Functional requirements, business rules, validation rules, API endpoints, expected UI behavior   |
| `HQA_Take_Home_Task`               | Assignment expectations for test execution, bug reporting, automation, and strategy deliverables |
| `Test Plan - Single Bet Placement` | Previously prepared test plan with prioritized test scenarios                                    |

---

## 4. Feature Context

The feature allows a user to place a **single bet** on an upcoming football match outcome.

Key product rules and constraints:

- Platform: Desktop Web Application
- Sport: Football / Soccer only
- Event type: Upcoming / Pre-match events only
- Bet type: Single bet only
- Stake range: `€1.00` to `€100.00`
- Stake precision: up to 2 decimal places
- Currency: EUR
- Balance starts from `€125.50`
- Only one active selection can exist in the bet slip
- Potential payout is calculated as: `stake × odds`

---

## 5. Execution Scope

### 5.1 Executed Scope

| Area                | Included? | Notes                                                |
|---------------------|----------:|------------------------------------------------------|
| Match list          |       Yes | `<notes>`                                            |
| Odds selection      |       Yes | `<notes>`                                            |
| Stake validation    |       Yes | `<notes>`                                            |
| Balance update      |       Yes | `<notes>`                                            |
| Success receipt     |       Yes | `<notes>`                                            |
| Error modal         |        No | `Could not find case for error modal to be appeared` |
| Date filter         |       Yes | `<notes>`                                            |
| Odds filter         |       Yes | `<notes>`                                            |
| Exploratory testing |       Yes | `<notes>`                                            |

### 5.2 Out of Scope for This Execution

- Live betting
- Multi-bets / accumulators
- Other sports
- Mobile-specific UX
- Real payment provider behavior
- Real sports data provider integration

---

## 6. Test Environment

| Item                         | Value                                           |
|------------------------------|-------------------------------------------------|
| OS                           | Windows 11                                      |
| Browser                      | Chrome 149.0.7827.155 - latest for testing date |
| Screen Resolution            | `1920*1080`                                     |
| Network                      | Stable                                          |
| Test Data Reset Used?        | Yes                                             |
| Balance Reset Endpoint Used? | Yes                                             |
| API Tool                     | Swagger, Python requests                        |

---

## 7. Test Data Used

| Data Item               | Value            | Notes                                    |
|-------------------------|------------------|------------------------------------------|
| User ID                 | `<your-user-id>` | Used in UI query param and API header    |
| Initial Balance         | `€125.50`        | Expected starting balance                |
| Valid Stake             | `10.00`          | Used for happy path                      |
| Below Minimum Stake     | `0.99`           | Negative validation                      |
| Above Maximum Stake     | `100.01`         | Negative validation                      |
| Invalid Precision Stake | `10.001`         | More than 2 decimals negative validation |
| Invalid Match status    | `PAST`           | Betting for events that PAST             |

---

## 8. Execution Summary

| Metric                                     |  Result |
|--------------------------------------------|--------:|
| Total scenarios planned for this execution |     `3` |
| Scenarios passed                           |     `1` |
| Scenarios failed                           |     `2` |
| Scenarios blocked                          |     `-` |
| Defects found                              |     `5` |
| Critical defects                           |     `1` |
| Major defects                              |     `2` |
| Medium defects                             |     `2` |
| Low defects                                |     `-` |
| Final QA Status                            |  `Fail` |

### Summary Notes

>The main happy path was successful - user is able to make one single bet for match event. 1 critical issue has been found and several validation defects were found around stake input and receipt consistency. Could not be approved from QA part

---

## 9. Executed Test Scenarios

> Top prioritized tests executed for Test application.

| Test Case ID | Scenario Title                                                                      | Priority | Result | Linked Bug ID(s)     |
|--------------|-------------------------------------------------------------------------------------|----------|--------|----------------------|
| TC-001       | User is able to make single bet for upcoming football match event.                  | Critical | Fail   | `BUG-001`, `BUG-002` |
| TC-002       | Stake Boundary Validation User is not able to make bet for PAST match event status. | Critical | Fail   | `BUG-003`            |
| TC-003       | User is not able to make single bet for extending stake limits.                     | High     | Pass   | `-`                  |

---

## 10. BUGs list

> Severity Guidelines

| Severity | Meaning                                                           | Example                                                                              |
|----------|-------------------------------------------------------------------|--------------------------------------------------------------------------------------|
| Critical | Core business flow is broken or financial data is corrupted       | Valid bet cannot be placed; balance is deducted incorrectly; invalid bet is accepted |
| Major    | Important validation or user flow is broken                       | Stake above maximum is accepted; receipt shows wrong selection/odds                  |
| Medium   | Feature works but important UX or edge-case behavior is incorrect | Unclear error message; filter result inconsistency                                   |
| Low      | Minor visual/content issue with low business impact               | Text alignment, typo, minor spacing issue                                            |

---

> Items list

### BUG-001 — User see incorrect bet payout value in success pop-up message

| Field              | Value                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
|--------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Severity           | Major                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| Reproduction steps | 1. Open main page via URL - `https://qae-assignment-tau.vercel.app/?user-id=<your-user-id>`. Use your user-id for authorization<br/>2. Select any desired UPCOMMING match event from suggested list<br/>3. Select bet winner option from the parametrization list.<br/> 4. Verify that in Rigth-side Bet slip section desired bet information appears<br/>5. In the stake input field section fill `10.00` bet value for staking. <br/> 6. Verify that Potential amount is calculated and `PLACE BET` button is displayed and enabled.<br/> 7. Click on `PLACE BET` button to confirm your staking<br/> 8. Verify betting result pop-up window appears with proper info and your balance recalculated successfully. |
| Expected result    | After clicking on `PLACE BET` button `Bet Placed Successfully` modal window should appear. It will contain Bet ID value, your proper selected for bet Match info, your actual stake value `€10.00` and current odd value `2.15`, potential payout section with correct calculated amount `€21.50`. In the bottom you will see betting time and enabled `Close` button.                                                                                                                                                                                                                                                                                                                                              |
| Actual result      | Potential payout section contains INCORRECT value that should be calculated. Current value is - `€20.00`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
| Business impact    | Player could be confused and have understanding bias for bet that has been placed. It could cause negative feeling and potential risk for customer service.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| Evidence           | Potential payout section contains INCORRECT value that should be calculated. Current value on real pop-up window is - `€20.00`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| Source of finding  | `TC-001`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |

---

### BUG-002 — User see incorrect balance amount after betting.

| Field              | Value                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
|--------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Severity           | Medium                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| Reproduction steps | 1. Open main page via URL - `https://qae-assignment-tau.vercel.app/?user-id=<your-user-id>`. Use your user-id for authorization<br/>2. Select any desired UPCOMMING match event from suggested list<br/>3. Select bet winner option from the parametrization list.<br/> 4. Verify that in Rigth-side Bet slip section desired bet information appears<br/>5. In the stake input field section fill `10.00` bet value for staking. <br/> 6. Verify that Potential amount is calculated and `PLACE BET` button is displayed and enabled.<br/> 7. Click on `PLACE BET` button to confirm your staking<br/> 8. Verify betting result pop-up window appears with proper info and your balance recalculated successfully.<br/> 9. Click on `Close` button to close modal and verify your balance after bet. |
| Expected result    | User balance should be automatically recalculated after bet done successfully. For ex. if our initial balance was `€125.5` and bet was `€10.00` - so balance should become `Actual balance - bet = new balace` `€115.50`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
| Actual result      | Player balance does not change after bet has been done successfully. Only AFTER page refresh - balance will become as expected calculation.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| Business impact    | Player could be confused and have understanding bias for bet that has been placed. It could cause negative feeling and potential risk for customer service even that balance will be correct after refresh.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| Evidence           | After bet done - balance does not change. Refreshing page - balance will change.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| Source of finding  | `TC-001`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |

---

### BUG-003 — User is able to place a bet for PAST match event.

| Field              | Value                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
|--------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Severity           | Critical                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| Reproduction steps | 1. Open main page via URL - `https://qae-assignment-tau.vercel.app/?user-id=<your-user-id>`. Use your user-id for authorization<br/>2. Select any PAST match event from suggested list<br/>3. Select bet winner option from the parametrization list.<br/> 4. Verify that in Rigth-side Bet slip section desired bet information appears<br/>5. In the stake input field section fill `10.00` bet value for staking. <br/> 6. Verify that Potential amount is calculated and `PLACE BET` button is displayed and enabled.<br/> 7. Click `PLACE BET` button to create bet for PAST match event. |
| Expected result    | 1. For past bet case after clicking on `PLACE BET` should ERROR pop-up window appear with error message description that bet could not be set for match event that in PAST status.<br/> 2. User should not be able to place bets for PAST match event. <br/> 3. User balance should not be changed after invalid betting case.                                                                                                                                                                                                                                                                 |
| Actual result      | User is able to make a bet for PAST match event. Bet will be successfully finished with pop-up, balance will be recalculated.                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| Business impact    | User can waste money for match event that has been held already and will not payout in this case. Business will lose money and customers.                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| Evidence           | User is able to make a bet, balance changes.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| Source of finding  | `TC-002`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |

---

### BUG-004 — User is able to make several bets for one single match event.

| Field              | Value                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
|--------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Severity           | Major                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| Reproduction steps | 1. Open main page via URL - `https://qae-assignment-tau.vercel.app/?user-id=<your-user-id>`. Use your user-id for authorization<br/>2. Select any desired UPCOMMING match event from suggested list<br/>3. Select bet winner option from the parametrization list.<br/> 4. Verify that in Rigth-side Bet slip section desired bet information appears<br/>5. In the stake input field section fill `10.00` bet value for staking. <br/> 6. Verify that Potential amount is calculated and `PLACE BET` button is displayed and enabled.<br/> 7. Click on `PLACE BET` button to confirm your staking<br/> 8. Verify betting result pop-up window appears with proper info and your balance recalculated successfully.<br/> 9. Click on `Close` button to close modal and verify your balance after bet.<br/> 10. Do the same steps for make new bet for the same match event. <br/> 11. Try to click `PLACE BET` button to create additional bet for match event. |
| Expected result    | For additional bet case after clicking on `PLACE BET` should ERROR pop-up window appear with error message description that bet could not be set more than 1 time for 1 same match event.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| Actual result      | User is able to make a bet for the same single match event after ther first bet has been done successfully. Pop-up window will appear, balance recalculated, bet placed.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| Business impact    | This is the one of the main business functional requirements related to core feature. If user do more that single bet for the same match event it can cause failures or incorrect behavior in main calculations of application.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| Evidence           | User is able to make a bet for the same single match event. All actions for real betting are in place.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| Source of finding  | `Exploratory testing`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |

---

### BUG-005 — Odds filter has incorrect behavior for invalid ranges.

| Field              | Value                                                                                                                                                                                                                                                                                                                     |
|--------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Severity           | Medium                                                                                                                                                                                                                                                                                                                    |
| Reproduction steps | 1. Open main page via URL - `https://qae-assignment-tau.vercel.app/?user-id=<your-user-id>`. Use your user-id for authorization<br/>2. Click on `Odds` filter field and wait for filtering section will be visible.<br/> 3. Fill `1.00` for min odd and `1000.01` for max odd. <br/>4. Click on `Apply` filtering button. |
| Expected result    | For less and more than boundary values for odds range should appear error message with clear cause identification, values should be rejected.                                                                                                                                                                             |
| Actual result      | Values will not be rejected, error message does not appear. Values will be automatically set up as `1.00` for min and `10.0` for max.                                                                                                                                                                                     |
| Business impact    | Does not block main functionality of betting. Can be restored and bet successfully. This issue can cause negative User experience and incorrect filtering for desired matches.                                                                                                                                            |
| Evidence           | Values will not be rejected, error message does not appear.                                                                                                                                                                                                                                                               |
| Source of finding  | `Exploratory testing`                                                                                                                                                                                                                                                                                                     |


## 11. Final QA Conclusion

### Overall Result

>Fail

### Conclusion

> The main happy path was successful - user is able to make one single bet for match event. Could not be approved from QA part.

