---
name: test-standard
description: House rules for tests: write the failing test first where there is one right answer, test behaviour through the public interface, prefer real code to mocks, keep tests fast and offline. Use when writing or changing tests, adding a feature with checkable behaviour, or fixing a bug.
---

# Tests

A test is proof that a behaviour works, kept so the proof can be run again tomorrow.

## When to write the test first

| Situation | Test first? |
|---|---|
| Logic with one right answer: a calculation, a parser, a checker, a rule | Yes |
| A bug fix | Yes: a test that fails because of the bug |
| An exploratory spike, a page layout, generated code, a config file | No; say so, and test what settles |

## The loop

1. **Red.** Write one small test. Run it. See it fail for the right reason.
2. **Green.** Write the least code that makes it pass. Run the whole suite.
3. **Tidy.** Clean up only while everything is green. Then the next test.

A test that has never been seen failing proves nothing: it may be testing the wrong thing.

## Rules

1. **Find the project's own test command first.** Read the Makefile, the README or the CI file. Do not guess.
2. **Test what the code does, not how.** Call the public function and check the result.
   A test tied to internals breaks on every clean-up.
3. **Prefer real code to mocks.** Fake only what is slow, costs money or leaves the machine:
   a model call, a cloud service, the clock.
4. **One behaviour per test.** The test name says the behaviour: `test_refund_over_limit_is_refused`.
5. **Mostly small tests.** Many unit tests, some tests across modules, a few end-to-end tests
   for the main paths.
6. **Tests run offline, cost nothing and give the same result every time.** Fix the seed, the clock and the data.
7. **No test for a feature nobody asked for.** Tests follow the plan, not the imagination.
8. **A bug is not fixed until its test exists.** The test fails before the fix and passes after.
9. **Never weaken a test to make it pass.** If the test is wrong, say why, then change it.
10. **Never claim a pass without the output.** Run the suite and show the summary line.

## Before finishing

- Did each new test fail before the code was written?
- Does the whole suite pass, not only the new tests?
- Would the test still pass after an honest clean-up of the code?
- Is anything untested? If so, name it under "not tested".
