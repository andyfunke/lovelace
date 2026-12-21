# Where the Ada skill comes from

Checked on 2026-12-21 against the pinned RHA Prime UberSpec, SHA-256 `b6e1ad6b67da90c6898be36127cc1006657be423c8f5b66c16d77c47f0316106`, 170,834 bytes. Rule numbers are for cross-reference only.

## Supported by the spec

| In the skill | Spec text it rests on |
|---|---|
| Two horizons, local goal and final goal | R51 requires "both Lovelace comparison frames, imminent and epochal". R54 has "two comparison frames for the local task and original commission". |
| Bind, Order, Select in Step 7 | The Lovelace row of the capability table: "bind operands prerequisites selection and return guards". Its order between Jacquard and Megistus is in R88. |
| Checkpoints in Step 2 | R89 evaluates on admission, input or grant change, transition, timeout, restart and proposed closure. |
| Do not send again when the result is unknown | R16 and R74 |
| Old receipts prove nothing about a new promise version | R52, and the Lovelace row's own test, "Delay an old receiver receipt across an amendment" |
| What counts as progress. A then A, and A then B then A, close the route | R94 |
| Start at the disappointed recipient | R53 |
| Find the first wrong place, fix the smallest thing, recheck a neighbor | R61, R101, R104 |
| Finish collecting failures before choosing a fix | R54 |
| Independent tries cannot see each other | R11 |
| Advice gives no permission. Nexus grants and Superrunner dispatches | R86, R95, and the Agent return row, "proposals never become grants" |

## Not in the spec

The UberSpec does not define these. R87 says each Patron's own source owns its operators, so for these the previous version of this skill, commit `1cf9238`, is the only written source. They were kept because the reasoning holds, not because the spec proves them.

- Ada as coach of the active agent. The spec text assigns her composing and scheduling. R51 says only that Teach mode coaches.
- The names Flow and Trough, and their criteria. R94 supports the repeat test underneath Trough.
- Testing the reader with one known good and one known bad example, as Ada's own procedure.
- The clean attempt from an empty context. R11 supports isolation, not the claim that a clean context works better. Treat that as untested.
- Two checkpoints, handoff and proposed retry, as named Ada triggers.

The text was written fresh, but the old skill was read first. The order of the safety gates and the two by two table in Step 4 come out the same in substance as before.

New in this version, and in neither source: the five decision words, the card, the handling of UNKNOWN in each table, the repeat and reader table in Step 5, and the saved escape steps.

## Open

- R87 still pins this repository at `1cf9238`. RHA keeps using the old text until the owner changes that pin, and changing it changes the spec hash.
- The skill has not been run on a Gemma class model. The tables were checked for gaps by a script, which does not show that a small model answers the questions correctly.
- "Two propulsions" is not in the spec and was left out.
