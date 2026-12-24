# Safety checklist — supervised-desktop-control

Run this before the first action and again after any error.

## Before the first action

- [ ] The end state is observable, not a click script.
- [ ] The never-unattended list is written down (send, delete, pay, publish, grant, change password).
- [ ] A human who can click Confirm is present, or the task has no risky steps.
- [ ] The agent's overlay is excluded from captured frames.
- [ ] A stop path exists and was tested once (mouse takeover, key chord, stop control).

## During the run

- [ ] One step at a time, with a fresh observation before each.
- [ ] Each step records proposal, dispatch, settlement and verification separately.
- [ ] Held input has a maximum hold time and a release path.
- [ ] A failed expectation stops the run instead of retrying the same action.

## After the run

- [ ] The end state is checked on screen, not from the tool's return value.
- [ ] Anything unverified is reported as unverified.
- [ ] The steps that needed confirmation are listed for the human.
