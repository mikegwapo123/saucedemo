# SauceDemo Test Account Behavior

The instructor guideline states that the public test accounts are not interchangeable. This project separates published account purpose from behavior actually exercised by the automated suite.

| Account | Published purpose / expected distinction | Observed in this project run |
|---|---|---|
| `standard_user` | Baseline account for normal shopping behavior. | Used for inventory, cart, checkout, order, and logout tests. |
| `locked_out_user` | Login is rejected. | The login error contained the locked-out message; the test passed. |
| `problem_user` | Used to investigate application anomalies. | Login reached inventory and six product cards were present. Downstream anomaly behavior was not asserted in this project. |
| `performance_glitch_user` | Used to observe slower response behavior. | Login reached inventory within the configured extended explicit wait. Per-account latency was not separately measured. |
| `error_user` | Used to investigate application errors. | Login reached inventory and six product cards were present. Error-specific downstream behavior was not asserted. |
| `visual_user` | Used to investigate visual inconsistencies. | Login reached inventory and six product cards were present. A visual-comparison baseline was not part of this suite. |

The special-account tests are characterization checks, not a claim that those accounts behave exactly like `standard_user`. No special-account anomaly is filed as a general application defect. See `BUG_REPORTS/bug_reports.md` for the defect classification from the recorded run.
