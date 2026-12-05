# Rock, Paper, Scissors

## RPS-001: Play a round

**Purpose:** one person plays a quick round against the computer.

- Choose rock, paper, or scissors. The computer chooses one move for that round.
- Display both choices and the result: **You win!**, **Computer wins**, or **It’s a tie**.
- Choosing again starts an independent round. No score or saved history.
- Keep the supplied interface and server. Name/color changes can wait until the rules work.

### Expected results

Results are from the **player’s perspective**. `determine_winner(player, computer)` in `game.py` returns `win`, `lose`, or `tie`. Inputs are the lowercase moves below; the supplied server rejects other choices.

| Player | Computer | Expected return |
| --- | --- | --- |
| rock | rock | tie |
| rock | paper | lose |
| rock | scissors | win |
| paper | rock | win |
| paper | paper | tie |
| paper | scissors | lose |
| scissors | rock | lose |
| scissors | paper | win |
| scissors | scissors | tie |

### Agreed plan

- **Prediction:** rock (player) vs paper (computer) → the player loses, because paper covers rock. (My first guess had this backwards; the expected-results table corrected it.)
- **Rule:** each move beats exactly one other move (rock → scissors, paper → rock, scissors → paper). Same move = tie. `determine_winner` returns `tie` for equal moves, `win` if the player's move beats the computer's, and `lose` otherwise.
- **A valid losing round:** player rock, computer paper → `lose` → page shows "Computer wins".
- **An input the server should reject:** `lizard` (or a missing move) → HTTP 400 with "Choose Rock, Paper, or Scissors to play." The rule function is never called.
- **Scope:** one independent round only. No score, storage, accounts, or new framework. The supplied interface and server stay the same.

### Checks

Before coding, agree this small test plan with AI:

| Level | Cases and evidence |
| --- | --- |
| Unit — positive | All nine literal expected results above, including valid losses and ties. |
| Integration — positive | A submitted round uses the real rule function and displays both choices and the correct result. Fix the computer choice for the test. |
| Integration — negative | Reuse supplied missing/unsupported-move tests: HTTP 400 and a helpful explanation, without calling the rules. A crash is not the intended result. |
| E2E — positive | Add a real-browser round and replay in tests/e2e/test_round.py using the supplied live_server/page fixtures. Fix only the computer choice; use real rules and real HTTP. |

Use `unit`, `integration`, and `e2e` pytest markers. Run `.venv/bin/python check.py` for Black, Pylint, fast tests, and browser checks; then review the diff. Keep shared settings and meaningful assertions intact. The student still plays, inspects a rule and its test, and gives feedback. Browser automation does not establish every aspect of usability or application performance.

### Work record

- Issue: [#1 RPS-001: Play a round](https://github.com/Jefferson2036-droid/is218-rps/issues/1)
- Pull request: [#2 RPS-001: Play a round](https://github.com/Jefferson2036-droid/is218-rps/pull/2) · CI run: [Python checks (passed)](https://github.com/Jefferson2036-droid/is218-rps/actions/runs/47567736302)
- Implementation: [game.py](game.py), with `determine_winner` using a `BEATS` lookup.
- Tests: [tests/test_game.py](tests/test_game.py) (nine literal `unit` cases plus two `integration` real request/result rounds) and [tests/e2e/test_round.py](tests/e2e/test_round.py) (`e2e`: a real Chromium round, rock vs scissors → win, then a replay, scissors vs scissors → tie). The supplied missing/invalid-move tests in `tests/test_shell.py` are reused for the HTTP 400 cases.
- Checks actually run (Dec 5, 2026): Black passed; non-browser pytest 24 passed; the browser round-and-replay steps passed in Chromium through a Playwright script. The full `check.py` (Black, Pylint, pytest, Chromium E2E) passed in GitHub Actions: see the CI link above.
- One test and the mistake it catches: the unit case `("rock", "paper", "lose")` asserts `determine_winner("rock", "paper") == "lose"`. If the code had the rule backwards (rock beating paper) or read the result from the computer's side, it would return `win` and this test would fail.
- My played round: I played the game in the browser and the computer won most of my rounds. Exact moves for one round were not written down. Automated browser round (Chromium): rock vs scissors showed "You win!" with both choices; choosing Scissors again started a new round that showed a tie. Keyboard controls: NOT CHECKED.
- Help received: the rules, tests, and this record (including the prediction wording and the test explanation) were drafted with an AI assistant (Claude). I played the game and reported my round result.
