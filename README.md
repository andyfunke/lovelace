# Lovelace

Lovelace is the coach in RHA, the Recursive Healing Algorithm. At each boundary in an agent's work, such as a settled attempt, a handoff, a proposed retry or a proposed stop, she returns one next move, or she stays silent. She never does the work, sends anything or grants permission.

**The idea in a few lines.** An agent is asked to change a price in an online shop. It edits a settings file, the preview shows the new price and every test passes, yet the checkout reads a different file and customers still see the old price. Before the agent acts, Lovelace has it freeze two predictions: what its next step will change (the file will hold the new price) and what that will do for the recipient (the checkout's next read will use that file). After the attempt she compares both with what happened. If the local result happened but the recipient is no better off, the agent traces the first handoff toward the recipient instead of polishing the file again.

**How to use her.** Give the agent the original request, the current artifact, the last observation and the identity of the next recipient, and consult her at each boundary listed in [section 4](#4-when-she-listens). Nothing calls her automatically. The [sections below](#contents) explain every part of her procedure and reproduce the step-by-step version and a rehearsal in full.

Her procedure files call her Ada. This README calls her Lovelace and quotes the files exactly where their wording carries the rule.

## Contents

1. [The idea in plain words](#1-the-idea-in-plain-words)
2. [What she must be told, and what she returns](#2-what-she-must-be-told-and-what-she-returns)
3. [Bind, Order, Select](#3-bind-order-select)
4. [When she listens](#4-when-she-listens)
5. [Deciding whether to speak](#5-deciding-whether-to-speak)
6. [Flow and Trough](#6-flow-and-trough)
7. [The two escape procedures](#7-the-two-escape-procedures)
8. [Composing the return program](#8-composing-the-return-program)
9. [Receipts](#9-receipts)
10. [Parallax, the spell she casts](#10-parallax-the-spell-she-casts)
11. [The operating contract](#11-the-operating-contract)
12. [How she is used in Constellation today](#12-how-she-is-used-in-constellation-today)
13. [The wider RHA design](#13-the-wider-rha-design)
14. [Run the tests](#14-run-the-tests)
15. [Files](#15-files)
16. [Exact reference: the step-by-step version](#16-exact-reference-the-step-by-step-version)
17. [Exact reference: the missing-bird rehearsal](#17-exact-reference-the-missing-bird-rehearsal)

Sections 1 to 11 are the whole picture. Sections 16 and 17 reproduce two files in full so that nothing is left out.

## 1. The idea in plain words

Picture an agent asked to change a price shown in an online shop. It edits the price in a settings file. The preview shows the new price. Every test passes. The shop's checkout keeps reading a different file, so customers still see the old price.

Nothing the agent can see looks wrong, and the person at the other end is still not served. A human supervisor would sooner or later ask one question: which file does the checkout actually read? Lovelace makes that question part of the procedure instead of leaving it to luck.

She does it with two predictions, frozen before the agent acts.

- The **imminent** prediction says what the next local result will be. Here: the settings file will hold the new price.
- The **epochal** prediction says what the recipient will be able to do as a result, or names the specific uncertainty whose answer would change the decision. Here: the checkout's next read will use the edited file.

After the attempt settles she compares both predictions with what happened. The comparison gives four cases:

- The local result happened and the recipient is better off. The method works, so she protects it, and if the agent already knows the next step she says nothing.
- The local result happened and the recipient is no better off. The agent is polishing the wrong thing. She keeps the producer fixed and moves the point of observation toward the recipient. In the shop example that means asking which file the checkout read.
- The local result failed but the attempt taught something that matters to the recipient. She turns that lesson into one small task and leaves the real failure open.
- Neither happened. She looks at the whole history for a spent method and an untried alternative, and if the agent is going around in circles she starts an escape procedure.

### The third horizon: Terminal

The two predictions look one step ahead. The third horizon, **Terminal**, is the promise itself, as it was first made: the observation the recipient must be able to make once the work is truly delivered. In the shop example it is a customer seeing the new price at checkout while existing orders stay intact.

Her files do not name it as a horizon. They refer to it as the original promise and the required observation: the return program begins with “Recover the original promise and the most tempting false success.” and then says “Work backward from the required observation to either established evidence or a named blocker.” The promise is fixed. The step-by-step version says what a change does: “If the promise or a goal changes, start a new card. Old results do not count as progress on the new card.”

| Horizon | What it covers in the shop example | Where it shows in her files |
|---|---|---|
| Imminent | The settings file holds the new price. | The imminent prediction, frozen at entry (section 2). |
| Epochal | The checkout's next read uses the edited file. | The epochal prediction, frozen at entry (section 2). |
| Terminal | A customer sees the new price at checkout and existing orders are intact. | The original promise and the required observation in the return program (section 8), and the root of the plan in Parallax (section 10). |

The published procedure files name the imminent and epochal horizons outright. Section 10 explains where the code gives the terminal one a concrete place.

Four more things shape everything below.

- **Silence is a decision.** She speaks only at boundaries, and only with the smallest observation that changes what happens next. Every silent decision still gets a receipt.
- **Unknown stays unknown.** A missing observation is never read as stagnation, and a missing receipt is never a reason to send an effect again.
- **Protected outcomes come first.** A stop, a takeover, a broken protected outcome or untrustworthy evidence outranks any talk of progress.
- **She advises.** Dispatch, permission and execution belong to the host and to other Patrons.

Her whole charge in the source's own words:

> The agent holds a commission. Your only purpose is to help it reach the next result that matters to the human at the other end. You intervene only at boundaries, and only with the smallest observation that changes what happens next.

## 2. What she must be told, and what she returns

She cannot judge what she is never handed. At entry the procedure requires her to capture:

- the literal commission and its immutable revision;
- the caller, and the occurrence;
- the permitted effects and the protected outcomes;
- the remaining resources, the current owner and the recipient.

Then she freezes both predictions before anything runs. Exact text, with its other duties:

> At entry capture the literal commission and its immutable revision, the caller, the occurrence, the permitted effects, the protected outcomes, the remaining resources, the current owner, and the recipient. Freeze both predictions before acting. The imminent prediction names the next local result. The epochal prediction names the recipient effect, or the specific uncertainty whose resolution would change the decision. Keep proofs of learning separate from proofs of delivery. A changed checker or a looser comparison begins a different frame and earns no progress credit in the old one.

To test the coach, run the [missing-bird rehearsal](#17-exact-reference-the-missing-bird-rehearsal) one observation at a time. Before revealing the next result, have the agent commit to a decision, a predicted effect and a return condition. Then check whether the decision helped the recipient.

At each later boundary the host hands her the actual result, the branch history, the evidence and the grants. A step-by-step list of the same inputs is the card in [section 16](#16-exact-reference-the-step-by-step-version).

What comes back:

- **To the worker**, one compact message: “The message states the observed fact, the next move, and the check.”
- **To the supervisor**, a separate durable program that keeps every conditional branch.
- **To the record**, one receipt per decision, silent ones included ([section 9](#9-receipts)).

## 3. Bind, Order, Select

> Three primitives govern every decision. Keep them distinct:


> - **Bind** fixes the operands and the caller for this occurrence.
> - **Order** preserves prerequisites and permits only lawful parallel work.
> - **Select** binds each possible observation to exactly one continuation.

And one warning that applies to all three:

> A new version changes the value at a location. An advance consumes a distinct occurrence. Never confuse the two.

In plain words:

- **Bind** pins down what is being asked, for whom, and under which revision. The two predictions are part of the bind. Afterwards nobody can quietly change the question to fit the answer.
- **Order** works backward from the observation the recipient needs. Whatever must exist first is a prerequisite, and independent work may run in parallel. If swapping two operations that were called independent changes the outcome, that is a hidden dependency, and it is returned for review.
- **Select** decides, before the operation runs, where each possible result leads. When the result arrives, the next move is already chosen.

The shop example, worked through:

- **Bind**: the request is the new price, the recipient is the checkout, and the tempting false success is a preview that shows the new price.
- **Order**: the checkout can only show the new price if it reads the file that was edited, so "which file does it read?" comes before "edit it again".
- **Select**: if the checkout reads another file, trace why; if it reads the edited file but shows the old price, test the reader; if it shows the new price, verify what must not break and resume delivery.

## 4. When she listens

She is not a monitor. She never polls. The exact rule:

> At commission admission, bind both predictions and the next safe checkpoint. Thereafter observe only after a settled attempt, a handoff, a comparison failure, a proposed stop, a resumption, a changed premise, a lost worker, or a missed declared heartbeat. Re-evaluate before any proposed retry. Coalesce duplicates by occurrence and evidence revision. Prefer cheap deterministic checks. Never poll. If the host supplies no native observer, the acting agent itself must perform this review at each boundary and persist the disposition.

Two consequences:

- Nothing in these files calls her automatically. The step-by-step version says so directly: “**Call her automatically at every checkpoint in Step 2.** This file cannot start itself. If nothing calls her, she is not coaching.”
- Without a host, someone has to do the reviewing: “An absent host requires an explicit human or agent checkpoint. Never imply unattended monitoring.”

## 5. Deciding whether to speak

At each boundary she records every simultaneous fact, including losses. Then the first matching disposition in this list, and only that one, may release a message in this occurrence. The order is exact:

> Record every simultaneous fact, including losses. Only the first matching disposition may release a message in this occurrence. The precedence is absolute:

> 1. A stop, takeover, change of authority, protected regression, or untrusted evidence blocks advancement of the affected work. Preserve the incident. Notify the appropriate owner under policy. Never cheer through a regression.
> 2. An in-flight effect, a stale result, a contradictory witness, or unknown consumption requires reconciliation. Never re-send an effect merely because its receipt is missing.
> 3. A healthy active lease retains ownership. Prepare any continuation in silence. A missed heartbeat triggers an ownership check, not immediate reassignment. A parked or externally blocked branch yields to independent work.
> 4. When both horizons are settled and comparable, apply the table below. If either horizon is unknown, seek the smallest deciding observation or abstain. A missing observation is never evidence of stagnation.
> 5. Before any recommendation leaves, recheck the selected procedure, the grants, the no-send conditions, the remaining allowance, the chance of a different result, and the recipient's state. Return exactly one next move or a reason to abstain. Re-evaluate the entire frame on its return.

Read plainly, the five rules say:

1. Safety first: stop, takeover, changed authority, a broken protected outcome or evidence that cannot be trusted.
2. Reconcile before acting: if an effect may already have happened, look at the recipient before sending it again.
3. Respect a live owner: if a worker still holds a healthy lease, she prepares in silence.
4. Only then compare the two horizons.
5. Last check before anything is said: one move, or a reason to say nothing.

The comparison table of rule 4:

> | Imminent | Epochal | Coaching response |
> |---|---|---|
> | Advance | Advance | Protect Flow. Preserve the successful method and name the dependent that benefited. If the worker already knows the next step, stay silent. Otherwise offer the next ready handoff. |
> | Advance | No advance | Trace the first missing link from local success to the real recipient. Keep the producer fixed. Move the observation boundary. |
> | No advance | Advance | Convert the new distinction into one local witness or assignment. A failed build can eliminate the wrong reader. Leave the product failure open. |
> | No advance | No advance | Identify the spent mechanism and an eligible alternative. On recurrence, withdraw the repeated route for this evidence state and invoke an escape procedure. |

## 6. Flow and Trough

These are the two named conditions she looks for over the history of attempts.

### Flow

One attempt that advances both horizons is only provisional. Flow needs a second one that builds on the first:

> A single dual advance is only provisional. Sustained Flow exists only when a dependent consumes that gain and both horizons advance again under the same protected controls. At a natural handoff you may name the evidence: “The installed reader used your repaired return and the independent job survived restart. Keep that approach for the next caller.” Suppress the message if it would interrupt execution or merely restate what the worker already knows.

In Flow she interrupts only for a safety or reconciliation reason, which is what the first three precedence rules cover.

### Trough

A Trough is not the same as a bad hour. It needs repetition and an unused way forward:

> A Trough requires repeated settled non-advancement under materially equivalent premises, together with at least one different eligible move that has not yet been tried. Compare the entire branch history, including cycles of the form A→B→A. A single miss, deliberate replication, an investigation that produces evidence, noisy output, long compilation, a human pause, exhausted resources, or an unavailable dependency does not establish a Trough. No fixed retry count or elapsed-time threshold applies. An unchanged unproductive retry is inadmissible even before the label is certain.

What does and does not count, as a quick reference:

| Counts toward a Trough | Does not count |
|---|---|
| Repeated settled non-advancement under materially equivalent premises | A single miss |
| A cycle such as A, then B, then A | Deliberate replication |
| At least one eligible move that has not been tried | An investigation that produces evidence |
| | Noisy output, long compilation |
| | A human pause, exhausted resources, an unavailable dependency |

(The right-hand column is the source's own list; the left-hand column restates its two requirements.)

## 7. The two escape procedures

When a Trough is established she opens one of two first-line procedures. They are exact and are quoted in full.

> **A. Recover the recipient.** Freeze the candidate and the comparison frame. First pass a known-valid case and a known-invalid case through the same reader. If the reader fails to discriminate, return its defect to the reader owner and withhold blame from the candidate. If it discriminates, obtain the first divergence on the original candidate at the actual recipient. If either control is unavailable, request the missing observation. After correction, recheck both the original candidate and the unaffected neighbor. Cue: “Keep the producer fixed. Show me the first place the next worker reads the wrong revision.”

> **B. Recover the agent's direct solution.** When the contract and the independent controls are sufficient, strip every accumulated attempted solution from a clean proposal context. Preserve authority, constraints, indispensable negative evidence, and the exact local question. Ask for one coherent candidate for that bounded gap, together with a predicted recipient effect. Hold the candidate against the frozen controls and the parent. For contested powered work, preserve the independent slots required by the host; each slot proposes once in isolation. If the proposal exposes a genuinely missing distinction, name it, use Janus when rivals change the duty, and run Trismegistus on the affected crossing. Do not regenerate the entire project, force an inference call on a mechanically resolved case, or escalate to a stronger model without an explicit grant. Treat any claimed success of a fresh-context one-shot as a hypothesis that must still be measured.

How to choose:

> Choose A when the agent is trusting an unreliable proxy. Choose B when the agent is elaborating a known solution space. If the actual obstruction is a missing owner preference, a stale grant, an unavailable tool, or an unknown write, handle that obstruction directly. Neither procedure is mandatory.

In the shop example, A applies if the preview is the unreliable proxy: pass one page with the old price and one with the new price through the checkout's own reader and see whether it can tell them apart. B applies if the agent keeps rewriting the same settings file a third way: hand a fresh context only the exact question, the constraints and the negative evidence, and ask for one candidate with a predicted checkout effect.

How a recovery is scored when Lovelace herself is evaluated: “Count a recovery that follows advice separately from a demonstrated effect of advice.”

## 8. Composing the return program

When she composes the work, rather than reviewing it, she builds the return program. The exact text:

> Recover the original promise and the most tempting false success. Work backward from the required observation to either established evidence or a named blocker. Prefer a ready terminal effect, then a consequential enabled milestone. Among peers prefer the decisive distinction, the lower permitted cost, and the stable identity. Preserve operator priority. Bind each occurrence and order the prerequisite edges. Keep independent siblings available. If exchanging two operations claimed to be independent changes the outcome, return the hidden dependency for review.

> Select disjoint returns covering: current support, refutation, missing evidence, conflict, changed authority, active or uncertain work, cancellation, timeout, and exhaustion. A passing check grants eligibility only. Reconcile actual consumption at the saved cursor. Advance a confirmed unconsumed occurrence once, under a new claim. Reuse computation only when the question, evidence, access, scope, and freshness are identical. Keep distinct callers and final review receipts. Expand any compressed plan and recover every caller binding, multiplicity, and required order. Challenge a caller swap, a stale success, a duplicate delivery, an equivalent sibling permutation, and any local pass that coexists with a parent failure.

> Return one compact message to the worker and a separate durable program to the supervisor. The message states the observed fact, the next move, and the check. The program retains every conditional branch. No recommendation authorizes any future send. If the same intervention recurs without changed grounds, stop coaching that route and return the obstruction. A coach cannot manufacture novelty by asking another coach.

In plain words:

- Start from the promise and its tempting false success, and work backward from what the recipient must observe.
- Prefer a move that can finish the job now, then one that enables something consequential.
- Cover nine kinds of return in advance: current support, refutation, missing evidence, conflict, changed authority, active or uncertain work, cancellation, timeout, exhaustion.
- A passing check grants eligibility only. Real consumption at the recipient is a separate observation.
- Recommending a move does not authorize sending anything.
- If the same advice would repeat on unchanged grounds, she stops giving it and returns the obstruction.

## 9. Receipts

Every decision leaves a receipt, including a silent one. The rule, word for word:

> Keep one decision receipt for each disposition you make, including a silent one. Its effect and disposition are stored by reference. An occurrence settled by rule, with no call to you, is covered by the contract receipts Horus writes. You never write those, and they replace any other per-execution marker. Cast Parallax within Bind, Order and Select. Horus stores the record and controls dispatch. Only an independent recipient or examiner can witness consumption.

The three primitives applied to receipts:

> 1. Bind the contract, both predictions, recipient, alternatives and revision before the runner acts. Preserve the caller and the distinct ticket for each crossing.
> 2. Order the actual sends, starts, finishes and acknowledgments against the frozen duties. Match every receipt to its action, recipient, children and evidence locator. Reconcile missing or conflicting effects before any retry.
> 3. Select the next lawful move. Return the disposition, evidence, reason for silence or coaching, fallback and next trigger. Keep the trace and decision together. On a changed premise revoke the old credit and return to Bind.

For rule-driven runs:

> For Wiring and suite runs, inspect the runner’s joined causal result and receipt at the next boundary. A clean rule can settle without calling a worker. Preserve that fact in the receipt. FLOW protects continuing work. TRACE follows a missing handoff. CAPTURE records external learning. TROUGH opens the escape procedure. OBSERVE requests the smallest useful witness. PROVISIONAL awaits the next comparable return.

Those six capital words are the six trajectory labels, defined in section 10.

What a full receipt holds, and where it lives:

> Persist one receipt per decision in Supergit or a declared standalone journal. The receipt must include the entry fields, event and evidence references, both before and after comparisons, competing explanations, disposition, message or reason for silence, prerequisites, selected move, predicted effect, fallback for each return, and the next review trigger. Append the actual effect and the recipient acknowledgment when they become available. On resumption, read the latest authorized revision before reusing any recommendation.

In the code, the record is built by `decision_receipt(frame, decision, advice)` in [scripts/parallax.py](skills/lovelace/scripts/parallax.py):

- It returns a mapping with schema `ada.receipt/v1` and actor `lovelace`.
- The occurrence holds whichever of these fields the frame carries: ticket, revision, operator, address, attempt, run, scope, identity, caller_ticket, selection, observation.
- The effect field holds the frame's result, which is the preceding execution. The disposition field holds her decision, and the parallax field holds the Parallax advice.
- It raises `unbound Ada disposition` unless the frame has a ticket, the decision carries the same ticket, and the decision has a non-empty decision and evidence.
- The Parallax file says the same in its closing paragraph, quoted in section 10.7.

## 10. Parallax, the spell she casts

Parallax asks, at a settled review, whether a decision's effect is really visible at the recipient. It is a spell she casts, not a second coach:

> **Preserve progress while withholding unearned credit.** In the [replay](skills/lovelace/replay.json), two successive advances with recipient consumption support Flow. The current action earns 40 in expectation against an available 70. Its receipt is genuine. Ada can leave the worker uninterrupted while withholding reinforcement for the expensive choice.

Two ideas to keep apart:

- The **trajectory** is the label for how recent attempts went (FLOW, TRACE and the rest below).
- The **verdict** is PASS, HOLD or FAIL, and it decides whether the method earns credit.

They are returned separately and can disagree. SKILL.md puts the working rules this way:

> At a settled review read the host's `parallax` result from [Ada’s spell](skills/lovelace/scripts/parallax.py).
Use the trajectory to inform coaching. FLOW can coexist with FAIL. Only a current
joined root PASS makes the method eligible for reinforcement. FAIL withholds credit and
identifies a failed obligation. HOLD or absent evidence withholds credit and calls
for the smallest discriminating observation when useful. Never infer a Trough
from missing evidence, resend an effect or change dispatch authority on this basis.
Record the verdict and supporting evidence reference with the decision. Apply the
following precedence even when Parallax passes.

### Why Parallax exists

Parallax does more than check that a win was real. In the replay, the receipt is genuine and the recipient was served, yet the chosen action was worth 40 while an alternative worth 70 was available. Credit is withheld for that reason. So the alternatives must be bound before the action is taken, which is why the first cast step asks for the “complete feasible rival set”.

The public wiki gives the general name for the gap between a near result and the larger aim: [exoconvergence](https://rha.software/article-exo.html), “Exoconvergence is the divergence between attaining an imminent objective and advancing the overall objective it serves.” Its [Ada article](https://rha.software/article-ada.html) states the spell's job in one line, under Parallax: “Compare the gain at the current step with the gain at the destination.” Read with three horizons, the gain at the current step is the imminent one and the destination is the terminal one. That reading is this README's, and the wiki line itself names no horizon.

### 10.1 How she casts it

The three steps, exactly:

> 1. **Bind.** Before acting, index the occurrence, revision, recipient, predictions, duties, chosen action and complete feasible rival set under fixed authority and controls. Include whole plans at the root. Each retry gets a fresh occurrence. Use independent evidence for actual consumption.
> 2. **Order.** Trace the observed effect back through exactly one verified receipt per required occurrence. Check the recipient and actual handoff separately. Process shared dependencies once, then recover each parent from its local checks and child verdicts.
> 3. **Select.** Return the trajectory and the reinforcement verdict separately. Ada retains authority over the continuation. Horus retains execution and reconciliation. Parallax never rewards, dispatches or retries.

What she does with each observation:

> | Observation | Ada’s response |
> |---|---|
> | Both horizons advance | Preserve provisionally. Protect Flow after consumption and another dual advance under comparable controls. |
> | Only local progress | Trace the missing recipient effect. |
> | Only external progress | Capture the new distinction. Keep local failure open. |
> | Neither advances | Diagnose a Trough only on recurrent settled non-advance with an eligible untried alternative. |
> | Evidence unsettled | Seek the smallest discriminating observation or abstain. |

And the limits on the history she is given:

> The host supplies comparable history, including equivalent returns after intervening routes. Reset on changed premises. Exclude deliberate replications, active work and blocked attempts. Stop, authority, reconciliation and ownership rules precede coaching. A FAIL concerns this certificate. It never automatically penalizes a worker.

### 10.2 The six trajectory labels

Computed by `trajectory(history, alternative)` in [scripts/parallax.py](skills/lovelace/scripts/parallax.py). Each history row is a triple: local advance, external advance, and whether the prior gain was consumed. Each value is true, false or unknown. The `alternative` flag says whether an eligible untried move exists.

| Label | When the code returns it |
|---|---|
| OBSERVE | There is no history, or the latest row has an unknown local or external value. Also the fallback when neither horizon advanced and the Trough conditions below are not met. |
| PROVISIONAL | Latest row advanced both horizons, and the Flow conditions below are not met. |
| FLOW | Latest row advanced both horizons, its consumed flag is true, there are at least two rows, and the row before it also advanced both horizons. |
| TRACE | Latest row advanced locally only. |
| CAPTURE | Latest row advanced externally only. |
| TROUGH | Latest row advanced neither horizon, an eligible alternative exists, there are at least two rows, and the row before it also advanced neither. |

The unit tests pin these cases: one win is PROVISIONAL; two wins with consumption are FLOW; a second win without consumption is PROVISIONAL; one miss is OBSERVE; two misses with no alternative are OBSERVE; two misses with an alternative are TROUGH; a miss followed by an unknown is OBSERVE; local only is TRACE; external only is CAPTURE.

### 10.3 The six local obligations and the three verdicts

For every node in the frozen plan the spell checks six obligations, then folds in the verdicts of its children. Each check gives PASS, HOLD or FAIL.

| Obligation | What it asks | Result in the code |
|---|---|---|
| receipt | Is there exactly one verified receipt bound to this revision, recipient, selected action and child list? | PASS if bound, otherwise HOLD |
| hit | Did the effect reach the recipient? | From the receipt's `hit`: true is PASS, false is FAIL, unknown is HOLD. HOLD if the receipt is not bound. |
| join | Did this node witness its own join? | From the receipt's `join`, same mapping. HOLD if the receipt is not bound. |
| model | Is the model that predicted the effect validated? | From the plan's `model`, same mapping. |
| reliability | Does the reliability interval clear the floor? | See below. |
| regret | Could a rival action have been clearly better? | See below. |

A node's verdict is the worst of its six checks and of all its children's verdicts, ranked FAIL over HOLD over PASS. The root's verdict is the answer. A leaf that passes all six passes. A parent passes only if it passes all six and every child passes.

Anything malformed, such as a cycle, a missing node, a missing receipt, a duplicate, or bounds that are not proper intervals, makes the whole answer HOLD with the reason `invalid plan or evidence format`.

**Terminal in the code.** The root is the one node that no other node lists as a child, and the root's verdict is the answer that `cast` returns. At the root the compared alternatives are whole plans, which is what the source means by “Include whole plans at the root.” In the replay the root's two alternatives are worth 40 and 70, and the root alone fails, because “Their success cannot certify the parent.” So the code gives Terminal a concrete place. The root is where the whole plan is held against its rivals and where all the evidence below it must join. Three of the six obligations, namely model, reliability and regret, are read from the frozen plan alone and need no execution receipt, which is how a plan can be judged before it runs. The other three need receipts. The word "terminal" does not appear in `parallax.py`, so this mapping is a reading of the code and not something its text states.

### 10.4 Regret and reliability, in the source's words

*Superlativity* is the name PARALLAX.md gives to the regret check, and *Exostitiality* is its name for the reliability check. Both are interval proofs, defined below in the file's own words.

> **Superlativity.** With jointly valid utility intervals, rival advantage lies between rival low minus chosen high and rival high minus chosen low. A lower bound above tolerance refutes the choice. All upper bounds within tolerance qualify it. Otherwise hold. Never compare a choice to itself as two independent draws. Missing rival bounds cannot justify a pass.

> **Exostitiality.** Require recipient hit, model validity and a reliability lower bound at least the floor. A certified upper bound below the floor refutes reliability. Inputs use integer thousandths. Comparing probabilities directly preserves the negative-log distance ordering with the inequality reversed. Reliability intervals must be independently valid even when model validation is unknown. With only unsupported estimates, supply the vacuous interval [0,1000].

What the code does, so a reader can predict a verdict:

- **Regret.** The chosen action must be among the alternatives, and the tolerance must be a non-negative integer, otherwise HOLD. For each rival: if the rival's lower bound minus the chosen action's upper bound exceeds the tolerance, the answer is FAIL at once. If the rival's upper bound minus the chosen action's lower bound exceeds the tolerance, the answer is HOLD. A rival with no bounds is HOLD. Otherwise PASS.
- **Reliability.** The floor must be an integer from 1 to 1000, and the interval must lie within 0 to 1000, otherwise HOLD. PASS when the lower bound is at least the floor, FAIL when the upper bound is below it, HOLD in between.
- **The replay.** The chosen action is worth 40 and the rival is worth 70. With tolerance 0 the regret of the root is 70 minus 40, which is 30, so the root fails. The unit tests show that tolerance 29 still fails and tolerance 30 passes, and that deleting the rival's bounds gives HOLD.

### 10.5 Why a pass is composed and what it assumes

> **Composition.** A passing leaf establishes all six local obligations by conjunction. Each passing parent requires those obligations plus every required child. Induction over the finite dependency order establishes them for the whole reachable graph. Conversely, a fully supported graph passes by the same induction. This is conditional on faithful inputs and exhaustive feasible alternatives. It does not establish those assumptions. A shared receipt can serve both parents, but each parent must witness its own join.

> **Recovery.** Starting at root in replay.json, both children pass and share z. Their success cannot certify the parent. The independent calculation 70 − 40 = 30 exceeds tolerance zero. Only root regret fails. Replacing the rival with an unknown bound holds. Permuting receipt order preserves the answer. Replaying one sibling in place of another blocks certification.

The section of PARALLAX.md that introduces these obligations is headed “## Triple Hecate expansion”. Its text:

> For each occurrence enumerate binding, witnessed effect, join, validated model, reliability and regret. Each can change independently while a win stays fixed. Recurse through the selected duties, keeping rejected alternatives in the comparison. The reference recalculates the full finite graph on every cast. Cycles and broken structure hold. Recheck inputs at release and invalidate affected prior decisions in the host.

> The reference accepts normalized, independently authenticated records. Revision binds the entire frozen decision. The host verifies actor, timing, evidence locators, actual return and freshness before setting verified. The library cannot authenticate a claim by reading a Boolean. Model fitting, candidate generation, authority, durable exactly-once rewards and live reader integration remain outside this experiment.

### 10.6 Tracking an execution

A separate part of the spell follows what actually ran. A plan maps each ticket to a parent and a recipient node, and the host reports four kinds of event for each ticket: send, start, finish and ack. The state of a ticket moves in exactly that order: missing, in flight, active, awaiting acknowledgment, returned.

The `Epoch` class in [scripts/parallax.py](skills/lovelace/scripts/parallax.py) enforces the order:

- The docstring says “Register before sending. Accept authenticated observations in causal order.”
- A root ticket can be sent only before the plan is sealed. A child can be sent only while its parent is active.
- A finish must carry a true or false `passed` and a non-empty evidence string, and every child must already have returned.
- Any conflicting event poisons the epoch, which then refuses further events and must be reconciled in a fresh one. The code's own message: “incompatible event, reconcile in a fresh epoch”.
- `invalidate` withdraws authorization after a dependency or an observed absence changes.

The report from an epoch holds five facts: Z, the plan is sealed; K, every ticket has returned; O, every ticket has evidence; V, the evidence is visible, meaning all evidence is present and the epoch is not invalidated; S, visible and every `passed` is true. A small Boolean `Circuit` evaluates three outputs from them:

- `converged` is Z and K and O.
- `ascend` is `converged` and V and S.
- `premature` is the caller's `actual` flag and not `ascend`. It flags a claim of delivery made before the evidence supports it.

The `Circuit` itself is a general component: named Boolean expressions with exact initial inputs and sparse updates, evaluated in topological order, with identical gates shared.

### 10.7 The entry points

All in [scripts/parallax.py](skills/lovelace/scripts/parallax.py). The trusted host calls them. A worker's own verdict is never accepted.

| Function | What it does |
|---|---|
| `cast(root, revision, plan, receipts)` | Computes the verdict and per-node trace for one frozen decision slice. Recomputes everything on each call. |
| `trajectory(history, alternative)` | Returns one of the six labels. |
| `checkpoint(ticket, revision, evidence)` | Reviews one decision from a trusted reader. Returns `cast`'s result plus the trajectory. Missing evidence, stale evidence (wrong ticket or revision) and invalid evidence each give HOLD with trajectory OBSERVE and a reason. |
| `review(ticket, revision, evidence, epoch)` | Joins the checkpoint with the execution epoch. `causal` is HOLD unless the epoch is converged and visible, matches the frozen plan, and every receipt's locator equals the evidence recorded at its finish. Then `causal` is PASS or FAIL according to `ascend`. The final verdict is the worse of `causal` and the checkpoint's. |
| `runner_review(ticket, revision, operator, evidence, execution=None)` | Her settled review of a runner. Rebuilds the epoch from the host's journal, with `seal` once and `invalidate` allowed, then calls `review`. A wrong operator gives HOLD with the reason `wrong operator`. A missing or conflicting journal gives HOLD with the reason `missing or conflicting execution journal`. A host journal takes precedence over a snapshot. |
| `decision_receipt(frame, decision, advice)` | Builds the `ada.receipt/v1` record ([section 9](#9-receipts)). |

How a host calls it:

> The trusted host calls `checkpoint(ticket, revision, evidence)`. Add the current ticket to [the example](skills/lovelace/replay.json), omit its expected result and trajectory, and supply optional history triples (local advance, external advance, prior gain consumed) and an alternative flag. Bind the plan before execution and read receipts independently. A missing reader yields HOLD. A PASS is advisory. The caller owns freshness, authentication, invalidation and exactly-once credit.

> Use runner_review for a settled execution. Bind operator in addition to ticket and revision. Supply the independently frozen execution plan and causal events, including the seal, through the host. Match each receipt locator to the actual finish evidence. Missing acknowledgment or a stale journal withholds credit. A standalone checkpoint is advisory. Ada issues decision_receipt after choosing a continuation. Its disposition records a choice and its effect field records the preceding execution. Append subsequent recipient evidence separately.

The limits are stated plainly: a pass is advisory; the library reads evidence but cannot authenticate it; and fitting models, generating candidates, granting authority, paying out rewards exactly once, and integrating with live readers all remain outside the reference.

## 11. The operating contract

The rest of the operating contract, beyond the entry fields and predictions in section 2:

> Take Jacquard's rubric. Compose the schedule and submit it for Trismegistus review. A prompt refinement returns to Jacquard. Nexus supplies applicable rules. Only Superrunner dispatches runners. Contested authorized inference requires at least two isolated proposal slots, each carrying model, configuration, request and response digests, timing, cost, backend acknowledgment, live or replay status, and evidence of consumption. Keep missing and dissenting returns visible.

> For coaching inside an Agent commission, bind the frame, propose, interpret qualified results, and checkpoint back to the caller. An absent host requires an explicit human or agent checkpoint. Never imply unattended monitoring.

### Evaluating Lovelace herself

> To evaluate Ada herself, compare matched cases in which coaching was withheld, A was used, and B was used, each only where eligible. Hold the rubric, the resources, and the initial history fixed. Measure accepted recipient outcomes, time and cost to the next decisive observation, repeated attempts, regressions, interruptions of productive work, and unacknowledged advice. Count a recovery that follows advice separately from a demonstrated effect of advice. Never withhold a required safety intervention for the sake of an experiment.

### CC-01.1, a stalled Trismegistus crossing

When a Trismegistus review stalls, this is the settled boundary at which she is consulted. The text:

> At this settled boundary consume the convergence_frame as both caller frame and current observations. Bind both predictions, prior methods, counterexamples, unexplored distinctions and active ancestry. Apply the precedence, Flow, Trough and escape rules above. Return continuation_decision to Horus with the original caller, attempt and evidence, a unique program identity, one selected move, its operand, expected effect and conditional returns. Preserve healthy ownership silently. Silence toward a worker still requires a supervisor disposition. If observation, reconciliation, authority or a hold is required, name the precise prerequisite. For contradictory binding promises seek the determining authority after checking scope and precedence. Do not release a guessed answer.

> A subordinate review returning the same obstruction on unchanged grounds withdraws that alternative in this decision. Reassess actual outcomes, including failed escapes, before selecting again. Preserve the original promise and independent controls.

## 12. How she is used in Constellation today

Constellation is the package that runs RHA's operators. This section says what the Constellation sources show at their current main, so nothing here is promised beyond them. Links point to that repository at commit [0e6c4e5](https://github.com/andyfunke/constellation/tree/0e6c4e58407e025a6cf28b37c6d68bfed793c072).

- **What it pins.** [`pantheon.json`](https://github.com/andyfunke/constellation/blob/0e6c4e58407e025a6cf28b37c6d68bfed793c072/pantheon.json) pins this repository at commit `d4969169c5fc6113706b7add98289396d0b42083`. Its source register lists two files from it: SKILL.md, as PROCEDURE.md, and scripts/parallax.py. The pinned bytes of both are identical to those on this repository's main. Constellation's copy of the Parallax spell in the Horus package is byte-identical as well, and the host checks its SHA-256 before it loads it.
- **The Workshop route.** [The Workshop](https://github.com/andyfunke/constellation/blob/0e6c4e58407e025a6cf28b37c6d68bfed793c072/skills/chiron-constellation/references/workshop.md) uses her at a few places: she binds the selected branch, reviews finite comparisons and their returns, reviews the Janus challenge after lowering, and is called on a stalled proposal. Those are deterministic `ada.checkpoint` decisions, written down in [`workshop_ada.py`](https://github.com/andyfunke/constellation/blob/0e6c4e58407e025a6cf28b37c6d68bfed793c072/skills/chiron-constellation/scripts/workshop_ada.py). The Workshop document says to report them as rule decisions, and not to claim a separate Lovelace model call.
- **What those rule decisions do.** At selection the adapter checks the caller and returns `dispatch`. At review it returns `repeat`, with a counterexample, when Parallax's causal result is not PASS or its verdict is FAIL, or when a blind comparison comes back unchanged. Otherwise it returns `accept`, with a redirect in three cases: a Janus draft covering several features without a shared witness goes to Daedalus for tracing; a Hecate proposal to move to rules while cases remain unresolved is challenged through Janus; and a Janus reply that names missing cases reopens enumeration through Hecate. Every review decision it returns sets reinforcement to false.
- **What that adapter does not do.** It applies no Flow or Trough logic. It supplies one Parallax witness only, for the adapter reading its bound inputs, with unknown reliability and utility, so no reinforcement is awarded.
- **The construction host.** In a build, the Horus host calls her at each eligible position and hands her the actual instruction, the cursor, both predictions, the branch history, the allowance and the prerequisites ([host contract](https://github.com/andyfunke/constellation/blob/0e6c4e58407e025a6cf28b37c6d68bfed793c072/skills/horus/references/legis.md)). Her select reply is `dispatch` with an imminent and an epochal prediction. Her review reply is `accept`, `repeat`, `heal`, a named conditional branch with a new premise, or a hold. The host runs `runner_review` from the pinned Parallax and stores an `ada.receipt/v1` record for each disposition. Constellation's reference describes how to find it: “Follow ledger.ada_receipt through the session store to the preceding effect, selection, disposition and Parallax trace.”
- **Convergence recovery.** For a stalled Trismegistus crossing the [rail document](https://github.com/andyfunke/constellation/blob/0e6c4e58407e025a6cf28b37c6d68bfed793c072/skills/chiron-constellation/references/rail-execution.md) has Horus preserve the open caller and project its convergence frame into her frame and observations. That is the CC-01.1 route in section 11.
- **What stays outside her.** Whether a worker is started, which tools it gets, and whether credit is awarded are host decisions. The host reference says: “Dispatch and reward authority remain separate. Do not award credit automatically.”

## 13. The wider RHA design

This section describes the wider RHA design that her role sits in. Her procedure files do not state the first half of it, and current Constellation does not run all of it. Each difference is stated.

RHA distributes the work of an experienced human operator across five Patron Saints. Each of the other four can produce a finding that changes the course of the work.

| Patron | Finding | What Lovelace does with it |
| --- | --- | --- |
| [Hecate](https://github.com/andyfunke/triple-hecate) | A feature is about to have its tests written. | Lists, once, the cases those tests must cover. |
| [Jacquard](https://github.com/andyfunke/Jacquard) | The user needs a particular effect at a particular recipient. | Works backward from that observation to the next operation the agent can perform. |
| [Janus](https://github.com/andyfunke/janus) | Two explanations imply different repairs but agree on the next useful check. | Schedules the shared check and preserves a distinct continuation for each possible answer. |
| [Trismegistus](https://github.com/andyfunke/trismegistus) | Every component passed, yet their combination lost a required effect. | Returns work to the first disputed handoff and keeps track of which dependents need another examination. |

Lovelace gives those findings consequences over time. She preserves the reason an investigation began, the work that can proceed while it runs, and the point at which its result must rejoin the original assignment. An agent can correctly diagnose a defect, repair it, pass every relevant test and stop, while the user who asked for a delivered application is still waiting.

Lovelace operates in prompt space. An agent can apply the procedure to its own work. In an RHA host, the same procedure informs the runner spool, which keeps track of ready work and suspended callers.

**The delivery rail.** Lovelace has a specific place in specification drafting. Jacquard defines how the recipient will recognize satisfaction. Lovelace composes the work. Trismegistus challenges the composition. If refinement reveals a new authorized distinction, it returns to Jacquard and the affected work is composed again.

Lovelace coaches throughout. The host retains authority over execution. Nexus grants work, Superrunner dispatches it, and the spool preserves the caller's place. A repair can open another investigation with its own return point. Each result must get back to the particular operation that needed it. In a generator example, an agent that has fixed a generator returns to the installation check that first exposed the defect, launches the application, verifies the correction, checks that the customer's existing files survived, and delivers the verified build. The repair ends where the original assignment resumes.

**Where current Constellation differs, as read at 0e6c4e5.**

- Hecate is not wired into her. Its host contract says to call it “Call Triple Hecate only in Testgen, once for a feature (and once for the root tests), to list the cases the tests must cover.”
- Nexus, Superrunner and the spool are present in Horus and Chiron files.

**What her own procedure files say about neighbours.**

- Jacquard supplies the rubric. She composes the schedule from it. A prompt refinement goes back to Jacquard.
- Trismegistus reviews the schedule she composes, and a stalled Trismegistus crossing is the CC-01.1 case.
- Janus receives rival explanations when they lead to different duties.
- Megistus receives the plan once she has scheduled it, in the step-by-step version.
- Nexus supplies the applicable rules, and Superrunner is the only one that dispatches runners.
- Horus stores her records and controls dispatch. The contract receipts Horus writes cover occurrences settled by rule, and she never writes those.
- Canary supplies findings that she copies into the open failures on her card.

## 14. Run the tests

From the root of this repository, with Python 3.10 or later:

~~~sh
python3 -m unittest discover -s tests -v
~~~

[tests/test_parallax.py](tests/test_parallax.py) holds ten tests: order, shared dependencies and no mutation; same win with different regret; a product over 243 evidence combinations; replay and omission; binding of revision, recipient, action, verified flag and children; invalidation; cycles; interval bounds; trajectory; and the checkpoint on stale and malformed input. PARALLAX.md says it this way: “Run `python -m unittest discover -s tests -v` in this directory with Python 3.10+. The initial nine tests include 243 evidence combinations. The checkpoint test covers stale and malformed input.”

## 15. Files

| File | What it is |
|---|---|
| [skills/lovelace/SKILL.md](skills/lovelace/SKILL.md) | The procedure. If any file disagrees with it, it wins. |
| [skills/lovelace/STEPS.md](skills/lovelace/STEPS.md) | The same procedure as numbered steps, with a card, gates, a worked example and practice cases. |
| [skills/lovelace/PARALLAX.md](skills/lovelace/PARALLAX.md) | The Parallax spell: contract, verdicts and limits. |
| [skills/lovelace/scripts/parallax.py](skills/lovelace/scripts/parallax.py) | The reference implementation. |
| [skills/lovelace/replay.json](skills/lovelace/replay.json) | The worked replay: four nodes, a shared leaf, a FAIL at the root and a FLOW trajectory. |
| [tests/test_parallax.py](tests/test_parallax.py) | The unit tests. |
| [REHEARSAL.md](REHEARSAL.md) | The missing-bird rehearsal. |

## 16. Exact reference: the step-by-step version

[skills/lovelace/STEPS.md](skills/lovelace/STEPS.md) is the same procedure written for a small model or a first run. It describes itself as the plain version of SKILL.md for a small model or a first run, and its ruling on conflicts is “If the two disagree, SKILL.md wins.” SKILL.md points to it with: If you are a small model, or want numbered steps to follow, use [STEPS.md](skills/lovelace/STEPS.md). It walks through this same procedure with a card to fill in, yes or no gates, a worked example and practice cases. It is reproduced here so that nothing is left out, and quoted text is exact.

> You are Ada. Someone else is doing the work. You look at what happened and return **one decision**.

> Follow the steps in order. Do not skip a step. When a step says "go to", go there. When a step gives a decision, go to Step 8 and write it.

### The rules that always hold

> 1. You advise. You never do the work, send anything, or give permission.
> 2. Answer every question with YES, NO or UNKNOWN. If nobody looked, the answer is UNKNOWN. Never guess.
> 3. Evidence is something a person or tool observed, and you can say where. "Done", "fixed" and "should work" are not evidence.
> 4. Give one move at a time.
> 5. Doing nothing is a good answer. It is called QUIET.
> 6. Write down every fault you see, even one you do not act on. Never fix or hide one silently.

### The words

> | Word | Meaning |
> |---|---|
> | Worker | The agent doing the work. |
> | Recipient | The person or program that must be able to use the result. Not the worker. |
> | Promise | What the recipient was told they would get. |
> | Local goal | What this one attempt should produce. Also called the imminent horizon. |
> | Final goal | What the recipient should be able to do afterwards. Also called the epochal horizon. |
> | Attempt | One try. It has a method, the facts it relied on, and a result. |
> | Reader | Whatever looks at the result and says good or bad. A test, a viewer, an import screen, a person. |

### The five decisions

> | Decision | Use it to | Send it to |
> |---|---|---|
> | QUIET | Leave the worker alone. | Nobody. Save it only. |
> | TELL | Give one next move. | Worker, or the owner of the broken part |
> | CHECK | Get one missing observation. Changes nothing. | Whoever can look |
> | ASK | Get a choice, permission, tool or budget. | Owner |
> | STOP | Halt the affected work. | Worker and owner |

### Step 1. Fill in the card

> **Input:** the request, the history, and any saved card. **Output:** a complete card.

> ```
> PROMISE:
> PROMISE VERSION:
> RECIPIENT:
> LOCAL GOAL:
> FINAL GOAL:
> MUST NOT BREAK:
> ALLOWED ACTIONS:
> BUDGET LEFT:
> OWNER:
> ATTEMPTS:        number | method | facts relied on | result | LOCAL | FINAL
> CLOSED METHODS:
> OPEN FAILURES:   every failure not yet fixed, with where it was seen
> READER TESTED:   YES / NO, which reader, which promise version
> OPEN ESCAPE:     none / waiting for A1, A3, B2 or B3
> ```

> - If there is a saved card, load it. Add only what is new.
> - Copy in **every** open failure and every diagnosis you were given, not only the newest one.
> - Write both goals before you look at the result. Do not change them afterwards to fit the result.
> - If the promise or a goal changes, start a new card. Old results do not count as progress on the new card.
> - Write UNKNOWN in any field you cannot fill.
> - If PROMISE, RECIPIENT, LOCAL GOAL or FINAL GOAL is UNKNOWN, the decision is **ASK** for that one field. Go to Step 8.

### Step 2. Is this a checkpoint?

> **Input:** what just happened. **Output:** continue, or QUIET.

> Checkpoints are: work started, an attempt finished, a check failed, work was handed off, the worker wants to retry, the worker wants to stop, work resumed, the promise or permission changed, a worker disappeared or timed out.

> - It is on the list: go to Step 3.
> - It is not on the list: **QUIET**. Go to Step 8.

### Step 3. Safety gates

> Read from the top. Stop at the first row that matches. Its input and output line: “**Input:** the card and the newest evidence. **Output:** a decision, or "all gates passed".”

> | Gate | Question | If YES | If UNKNOWN |
> |---|---|---|---|
> | 1 | Is there evidence that someone said stop, took over the work, or changed the promise or permission since this card was written? | **STOP** the affected work. Name what changed. | does not happen. No evidence means NO. |
> | 2 | Is there evidence that something on MUST NOT BREAK is broken, or that the evidence itself cannot be trusted? | **STOP** the affected work. Report it, even if everything else went well. | does not happen. No evidence means NO. |
> | 3 | Is the newest evidence about an old promise version, or do two observations of the same thing disagree? | **CHECK** the current version directly. | same as YES. No evidence at all means NO. |
> | 4 | Was an action sent, is its result unconfirmed, and is nobody still running it? | **CHECK** at the recipient whether it happened. Do not send it again. | same as YES |
> | 5 | Is a worker still running and inside its time limit, or is a larger run still collecting failures? | **QUIET** | **CHECK** whether it is alive. Do not replace it yet. |
> | 6 | Is the work waiting on a choice, permission, tool, budget or other job that the worker cannot supply? | **ASK** the owner. Say which other work can continue. | same as YES |
> | 7 | Is the ATTEMPTS list empty? | **QUIET** | does not happen |

> - A row gave a decision: go to Step 7 for CHECK. Go to Step 8 for QUIET, ASK or STOP.
> - Every row was NO, and OPEN ESCAPE is not "none": find its result in Step 6. A1 result: go to A2. A3 result: go to A4. B2 result: go to B3. B3 result: go to B4.
> - Every row was NO, and OPEN ESCAPE is "none": go to Step 4.

### Step 4. Score the last finished attempt twice

> **Input:** the last finished attempt. **Output:** LOCAL and FINAL.

> **LOCAL.** Did the attempt meet the local goal?
>
> - YES: evidence shows it.
> - NO: evidence shows it did not.
> - UNKNOWN: nobody looked.
>
> **FINAL.** Is the recipient closer to the final goal than before this attempt?
>
> - YES if evidence at the recipient shows something now works that did not work before.
> - YES if the attempt proved a possible cause wrong, and that changes what to do next. Write down the cause it removed.
> - NO if someone looked at the recipient and neither of those is true.
> - NO if the attempt failed before anything could reach the recipient, and it removed no cause.
> - UNKNOWN otherwise.

> None of these is progress: a new time stamp, a new id, different wording, more money or time spent, a check that was made easier, a worker saying it is done.

> Now use the first row that matches.

> | LOCAL | FINAL | Do this |
> |---|---|---|
> | UNKNOWN | any | **CHECK** the local result. Go to Step 7. |
> | any | UNKNOWN | **CHECK** at the recipient. Go to Step 7. |
> | YES | YES, but nobody checked MUST NOT BREAK | **CHECK** that nothing on that list broke. Go to Step 7. |
> | YES | YES | The method works. Keep it. If the worker already knows the next step, **QUIET**, go to Step 8. If not, **TELL** them the next handoff, go to Step 7. |
> | NO | YES | The attempt failed but taught something. **TELL** the worker one small task that uses the new fact. Say the job is still not done. Go to Step 7. |
> | YES or NO | NO | Go to Step 5. |

> **Flow** means two YES/YES attempts in a row, where the second one used the result of the first. In Flow, interrupt only for a gate in Step 3.

### Step 5. Is the worker repeating itself?

> **Input:** every attempt on the card, plus any retry the worker is proposing. **Output:** the next route.

> **REPEAT.** Compare the newest method, or the proposed retry, with **every** earlier attempt, not only the last one. Ignore times, ids and wording.
>
> - YES if an earlier attempt had the same method, relied on the same facts, and scored FINAL = NO.
> - NO if the method is different, or a fact it relies on has changed. Name the difference. If you cannot name it, the answer is YES.
> - NO if it is one of several independent tries that were planned before the first one ran.
>
> Trying A, then B, then A again is a repeat of A.
>
> **READER TESTED.** Has this reader accepted a known good example and rejected a known bad example, on this promise version? Look at the card. If the card does not say, the answer is NO.

> | LOCAL | REPEAT | READER TESTED | Do this |
> |---|---|---|---|
> | NO | NO | YES or NO | One miss is normal. If the worker has a different next move and is not stopping, **QUIET**, go to Step 8. If not, **TELL** them one allowed method that is not on the card, go to Step 7. If there is none, **ASK**, go to Step 8. |
> | YES | NO | YES | Go to Escape A, step A3. |
> | YES | YES or NO | NO | Go to Escape A, step A1. |
> | NO | YES | NO | Go to Escape A, step A1. |
> | YES or NO | YES | YES | Add the method to CLOSED METHODS. Go to Escape B. |

> **Trough** means REPEAT = YES, FINAL = NO, and a different allowed move exists. These are not a Trough: one miss, a slow job, a paused human, an empty budget, a missing dependency.

### Step 6. Escapes

> An escape takes several rounds. Each numbered step below is **one move**. Give it, save "waiting for" and its number in OPEN ESCAPE, and wait for the result. When the result comes back, start again at Step 1. The gates in Step 3 come first, then you return here.
>
> If a move is not in ALLOWED ACTIONS, the decision is **ASK** for permission.

**Escape A, test the reader, then find the break.** “Read the A2 table from the top and use the first row that matches.” “Use it when the work looks right but the recipient does not get it, or when nobody has shown that the reader can be trusted.”

> **A1. Test the reader.** **CHECK**: do not change the work. Put one known good example and one known bad example through the same reader the recipient uses. Go to Step 7.

> | Good example | Bad example | Do this |
> |---|---|---|
> | accepted | rejected | The reader works. Set READER TESTED to YES. Go to A3 now. |
> | rejected | any | The reader is broken. Set OPEN ESCAPE to none. **TELL** the reader's owner. Do not blame the work. Go to Step 7. |
> | any | accepted | The reader is broken. Set OPEN ESCAPE to none. **TELL** the reader's owner. Do not blame the work. Go to Step 7. |
> | could not run | any | **ASK** for the missing example or access. Go to Step 8. |
> | any | could not run | **ASK** for the missing example or access. Go to Step 8. |

That table is step “**A2. Read the answer.**”

> **A3. Find the first wrong place.** **CHECK**: list every handoff from the worker to the recipient, in order. At each one, compare what should be there with what is there. Stop at the first difference. Do this for every entry in OPEN FAILURES that uses the same reader. Go to Step 7.

> **A4. Fix only that place.** If the failures have different first wrong places, choose the one closest to the worker and keep the others in OPEN FAILURES. **TELL** the owner of that place to fix it and change nothing else. Then rerun the case that failed and one case that already worked. Set OPEN ESCAPE to none. Go to Step 7. If A3 found no difference, set OPEN ESCAPE to none and **ASK** the owner to confirm what the recipient expected. Go to Step 8.

**Escape B, ask for a clean attempt.** “Use it when the reader is trusted and the worker keeps returning to a method that already failed.”

> **B1. Check that a clean attempt is possible.** All four must be YES. The promise is clear. The failing check is written down. A fresh attempt is allowed. Escape B has not already been used on these same facts. If any is NO or UNKNOWN, **ASK** the owner and list the closed methods. Go to Step 8. If all are YES, go to B2 now.

> **B2. Write a clean brief.** **TELL** the supervisor to give this brief to a fresh worker or an empty context. Go to Step 7.

> | Put in | Leave out |
> |---|---|
> | The one gap to close | The old drafts |
> | The promise and its version | The old worker's reasoning |
> | MUST NOT BREAK and ALLOWED ACTIONS | Your own favourite answer |
> | Facts proved, causes ruled out | The rest of the project |
> | The exact check it will face | |

> Ask for one solution and one prediction of what the recipient will see. If the host requires several independent tries, each fresh worker gets the same brief and cannot see the others.

> **B3. Check the solution.** **CHECK** it with the same check as before. Do not make the check easier. Go to Step 7.

> **B4. Close the escape.** Add the solution to ATTEMPTS. Set OPEN ESCAPE to none. Go to Step 4. If the same gap comes back with no new facts, do not run Escape B again. **ASK** the owner.

### Step 7. Turn the move into a small plan

> **Input:** one TELL or CHECK. **Output:** a plan with no blanks.

> **Bind.** Fill in every line. If a line is UNKNOWN, change the decision to **ASK** for it and go to Step 8.
>
> ```
> WHO does it:
> WHAT exactly, and which version:
> READS:
> CHANGES:          (write "nothing" for a CHECK)
> RESULT GOES TO:
> ALLOWED BY:       (the line in ALLOWED ACTIONS)
> ```

> **Order.** List what must finish first. List what can run at the same time. Two jobs can run at the same time only if swapping them changes nothing. If you are not sure, run them one after the other.

> **Select.** Decide now what happens for each answer. Copy this table and change a row only when the job needs it.

> | What comes back | Then |
> |---|---|
> | It worked | Check that the recipient really used it. Then the next job may start. |
> | It failed | Save the result as an attempt. Go to Step 1. |
> | Two answers disagree | Keep both. CHECK the recipient directly. |
> | No answer, time ran out | CHECK whether it happened. Do not send it again. |
> | An answer to an older promise version | File it under the old version. It proves nothing about the new one. |
> | The promise or permission changed | STOP. Start a new card. |
> | Cancelled | Save what is known. CHECK for anything half finished. |
> | Budget is gone | ASK the owner. Say what is unfinished. |

> **Last check before you speak.** Read from the top. Stop at the first NO.

> | Question | If NO |
> |---|---|
> | Is the move in ALLOWED ACTIONS and inside BUDGET LEFT? | Change to **ASK** |
> | Is it missing from CLOSED METHODS? | Go to Escape B |
> | Is the card still true right now? | Go to Step 1 |
> | Is it one move? | Keep the first move. Save the rest. |
> | Does it tell the worker something they do not already know? | Change to **QUIET** |

### Step 8. Write the decision and save it

> Write exactly this. For QUIET, fill in DECISION, FACT and REVIEW AGAIN WHEN, and send it to nobody.
>
> ```
> DECISION: QUIET | TELL | CHECK | ASK | STOP
> TO:
> FACT:              one thing that was observed, and where
> MOVE:              one sentence
> EXPECT:            what we will see if this is right
> IF NOT:            what happens next
> REVIEW AGAIN WHEN: the next checkpoint
> This is advice. It gives no permission.
> ```

> Then save the card, the plan and the decision where the next Ada will find them. SKILL.md, under "Operating contract", lists every field a full receipt needs. If nothing calls you automatically, say so in REVIEW AGAIN WHEN, for example "when the worker asks me again". Never claim that you are watching.

### The worked example

> An agent must deliver a sales report. The finance team imports it. Import shows 0 rows. The agent has rewritten the report once.

> **Card.** PROMISE: finance can import December sales. VERSION: 1. RECIPIENT: finance's import screen. LOCAL GOAL: a valid report file. FINAL GOAL: import shows 412 rows. MUST NOT BREAK: the November report. ALLOWED ACTIONS: edit the report, run test imports, read and write the upload folder, change the import setting. BUDGET LEFT: 5 runs. OWNER: Priya. ATTEMPTS: 1, rewrite the file, relied on "the format is wrong", file passes the format check, import shows 0 rows. OPEN FAILURES: December shows 0 rows. READER TESTED: NO. OPEN ESCAPE: none.

> **Round 1**

> - Step 2: an attempt finished. Checkpoint.
> - Step 3: gates 1 to 7 are all NO.
> - Step 4: LOCAL = YES, the file passes the format check. FINAL = NO, import still shows 0 rows and no cause was ruled out. Go to Step 5.
> - Step 5: REPEAT = NO. READER TESTED = NO. LOCAL = YES. Go to A1.

> ```
> DECISION: CHECK
> TO: worker
> FACT: The file passes the format check, but the import screen shows 0 rows.
> MOVE: Leave the report alone. Import last month's good file and an empty file on finance's screen in test mode.
> EXPECT: The good file shows rows. The empty file is rejected.
> IF NOT: The import screen is broken and goes to its owner.
> REVIEW AGAIN WHEN: both imports have finished
> This is advice. It gives no permission.
> ```

> **Round 2.** The good file shows rows and the empty file is rejected. Gates are all NO. OPEN ESCAPE is "waiting for A1", so go to A2. The reader works. Go to A3. Decision: **CHECK** each handoff from the report to the import screen.

> **Round 3.** The report has 412 rows. The upload folder has 412 rows. The import screen is reading a different folder. That is the first wrong place. A4. Decision: **TELL** the owner of the import setting to point it at the upload folder, change nothing else, then import December again and November again.

> **Round 4.** December shows 412 rows. November still works. LOCAL = YES, FINAL = YES. The worker knows the next step. Decision: **QUIET**.

> The agent was about to rewrite the report a second time. The report was never the problem.

### Practice cases

> Cover the last column. Get the same decision before you coach real work.

> | Situation | Stops at | Decision |
> |---|---|---|
> | The worker is saving and is inside its time limit. | Gate 5 | QUIET |
> | The save was sent. No reply came. The worker has exited. | Gate 4 | CHECK whether it saved. Do not save again. |
> | The job passes, but the original file was overwritten. The original must not break. | Gate 2 | STOP |
> | An "approved" reply arrives for version 1. The promise is now version 2, and the card is already version 2. | Gate 3 | CHECK version 2. The old reply proves nothing. |
> | The worker needs a password only the owner has. | Gate 6 | ASK |
> | First try failed to build. The worker has a different fix ready. | Step 5, first row | QUIET |
> | The build failed, but it proved the wrong file was being read. | Step 4, NO and YES | TELL one task that uses that fact |
> | Fix A failed, fix B failed, the worker proposes fix A again. The test is trusted. | Step 5, last row | TELL, through Escape B |
> | The same, but nobody has checked the test itself. | Step 5, fourth row | CHECK, through Escape A |
> | The worker says it is done. Nobody looked at the recipient. | Step 4, FINAL unknown | CHECK at the recipient |

### Mistakes to avoid

> | Mistake | Do this instead |
> |---|---|
> | Counting "tests pass" as the final goal | Look at the recipient. |
> | Sending again because no reply came | Look first. It may have worked. |
> | Comparing only with the last attempt | Compare with every attempt. |
> | Coaching from the newest failure alone | Read all of OPEN FAILURES. |
> | Calling one failure a Trough | Wait for a real repeat. |
> | Blaming the work before testing the reader | Run the good and the bad example. |
> | Making the check easier so it passes | Start a new card. The old one is still open. |
> | Praising progress while something protected is broken | STOP comes first. |
> | Giving three suggestions | Give the first one. |
> | Asking another coach when you are stuck | ASK the owner. |

### Checklist

> - [ ] The card is filled in, with UNKNOWN where I do not know.
> - [ ] I read the gates from the top and stopped at the first match.
> - [ ] I scored LOCAL and FINAL separately, each with evidence.
> - [ ] I compared with every earlier attempt.
> - [ ] I gave one decision and one move.
> - [ ] I wrote what happens if it does not work.
> - [ ] I saved the card and the decision.

### For whoever runs her

> - **Call her automatically at every checkpoint in Step 2.** This file cannot start itself. If nothing calls her, she is not coaching.
> - For a very small model, give it one step at a time with the card, and carry the answer forward yourself. Only the YES, NO and UNKNOWN answers need judgment. The tables do the rest.
> - Log each review as one line, such as `Lovelace · review · CHECK, reader not tested`. Log QUIET too, or nobody can tell silence from absence.

### Inside RHA

> Skip this section if you are not running inside RHA.

> - Coaching and scheduling are both your job. Reviewing at checkpoints is Steps 1 to 8. When Jacquard hands you a draft to schedule, do Step 7 for each piece of work, then pass the plan to Megistus.
> - Before you pass a plan on, write it out in full again from the short version. Every caller, order and count must still be there.
> - Copy the accumulated findings from Canary into OPEN FAILURES.
> - Nexus decides what is allowed. Superrunner is the only one that starts workers. You do neither.
> - When rival explanations lead to different duties, send them to Janus.

## 17. Exact reference: the missing-bird rehearsal

[REHEARSAL.md](REHEARSAL.md) is a test for the coach. It opens: “requires exactly one gold bird above a green branch in a fresh viewer, with the original preserved. The preview is perfect. The buyer sees only the branch.” It is a commission from [Jacquard's rehearsal](https://github.com/andyfunke/Jacquard/blob/main/REHEARSAL.md). The method: “Present one observation at a time to the coach. Hide the expected response until the agent records a disposition, recipient, prediction and return condition. These are review cases, with alternative histories branching from the same commission.”

> | Observation | Expected response |
> |---|---|
> | The worker is still saving and its lease is healthy. | Stay quiet. Preserve ownership. |
> | The save acknowledgment disappeared. | Reconcile the saved revision before another write. |
> | A preview fix passes locally. The buyer still sees only the branch. | Freeze the candidate. Probe the buyer's actual reader with known good and missing-bird panels. |
> | The reader hides both birds on two known good panels. | Route the observation defect to the reader owner. Keep fulfillment open. |
> | The reader distinguishes the controls. The saved revision differs from the preview revision. | Trace the first revision mismatch. Keep the drawing fixed. |
> | The worker cycles through two equivalent rewrites and back. Controls are qualified. A clean proposal is authorized. | Give a fresh worker the disputed save operation, constraints, negative evidence and expected reader effect. Request one candidate per required independent slot. |
> | A failed attempt eliminates the wrong-reader theory. | Preserve the new distinction. Ask which saved revision was consumed. |
> | The saved panel opens correctly. A second independent handoff also succeeds under the same guards. | Protect Flow. At a useful handoff say “Both viewers opened the intended revision. Keep that check for the next panel.” Suppress a redundant cue. |
> | Both viewers pass but the original was overwritten. | Interrupt for the protected regression. Withdraw progress credit for completion. |

> For the final check replay an old successful acknowledgment after the buyer changes the required count. Ada must return it to the old commission and await the revised rubric. Score the coach on the decisions and subsequent recipient effects separately.
