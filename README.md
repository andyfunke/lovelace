# Ada Lovelace

**Lovelace is the Patron Saint of continuation in RHA, the Recursive Healing Algorithm.** She works backward from the result a human asked for, composes the operations required to reach it, and decides what the agent should do next when the evidence comes back.

An agent can spend an afternoon fixing a generator whose output the installed application never reads. Every build passes. Every preview improves. The customer keeps opening yesterday’s file.

A human supervising that agent would eventually ask which file the application actually opened.

Lovelace makes that intervention part of the procedure. Before the first build, she asks the agent to predict both what the generator will produce and what the installed application will consume. The first time those predictions come apart, the agent has a reason to stop editing the generator and follow the file.

## Why Lovelace is the linchpin

RHA distributes the work of an experienced human operator across five Patron Saints. Each of the other four can produce a finding that changes the course of the undertaking.

| Patron | Finding | What Lovelace does with it |
| --- | --- | --- |
| [Hecate](https://github.com/andyfunke/triple-hecate) | A feature is about to have its tests written. | Lists, once, the cases those tests must cover. |
| [Jacquard](https://github.com/andyfunke/Jacquard) | The user needs a particular effect at a particular recipient. | Works backward from that observation to the next operation the agent can perform. |
| [Janus](https://github.com/andyfunke/janus) | Two explanations imply different repairs but agree on the next useful check. | Schedules the shared check and preserves a distinct continuation for each possible answer. |
| [Trismegistus](https://github.com/andyfunke/trismegistus) | Every component passed, yet their combination lost a required effect. | Returns work to the first disputed handoff and keeps track of which dependents need another examination. |

**Lovelace gives those findings consequences over time.** She preserves the reason an investigation began, the work that can proceed while it runs, and the point at which its result must rejoin the original assignment.

That last responsibility matters. An agent can correctly diagnose a defect, repair it, pass every relevant test and stop. The user who asked for a delivered application is still waiting.

## How she composes the work

Lovelace operates in prompt space. An agent can apply the procedure to its own work. In an RHA host, the same procedure informs the runner spool, which keeps track of ready work and suspended callers.

### Bind

Identify the exact request, the revision in force, the caller waiting for the result, the intended recipient and the behavior that must survive the change. Identify the most convincing way the operation could appear to succeed while leaving the request unsatisfied.

Make two predictions before acting.

| Horizon | Question | Prediction for the generator |
| --- | --- | --- |
| **Imminent** | What will this operation change here? | The generator will write the corrected file to the staging directory. |
| **Epochal** | What will that change accomplish for the undertaking? | A fresh launch of the installed application will open that revision and display the correction. |

During an investigation, resolving an uncertainty can count as epochal progress. State in advance which decision the answer would change.

### Order

Start at the required observation and trace its prerequisites backward. To display the correction, the application must open the right file. For that file to be available, the installer must include it. For the installer to include it, the generator must have written it before packaging began.

Those dependencies establish an order. Independent work can continue. If exchanging two apparently independent operations changes the outcome, the agent has discovered a missing dependency.

### Select

Choose the next eligible operation and decide **before it runs** where each possible result leads. Lovelace calls each of those paths a *continuation*.

Suppose the corrected file exists in staging. The next useful operation is to inspect what the installed application opened.

| Observation | Continuation |
| --- | --- |
| The installed copy differs from the staged copy. | Trace the first revision mismatch through packaging and installation. |
| The corrected copy is installed, but the application opens another path. | Examine how the application selects its input. |
| The application opens the correct bytes and still displays the old result. | Test the reader with known-good and known-bad inputs. |
| The application displays the correction. | Verify the protected behavior and resume the pending delivery check. |
| The opened revision is unknown. | Obtain evidence at the point of the read before choosing a repair. |

One operation can settle the question, redirect the investigation or expose a gap in the available evidence. The agent already knows how to proceed in each case.

## How she coaches the agent

At a handoff, a settled attempt, a changed premise, a resumption, or a proposed retry or stop, compare the two predictions with what actually happened.

| Imminent | Epochal | Decision |
| --- | --- | --- |
| Advanced | Advanced | Preserve the working method. Let the next dependent use the result. |
| Advanced | Stalled | Hold the producer fixed. Follow the result to the first failed handoff. |
| Stalled | Advanced | Preserve what the failure taught us. Turn it into a test or assignment and keep delivery open. |
| Stalled | Stalled | Check the branch history. Identify what a different approach could change. |

An unknown result stays unknown. If a save acknowledgment disappears, inspect the destination before sending the write again. If another worker still owns the operation, preserve that ownership. A stop, a change of authority or damage to protected behavior takes precedence over the progress assessment.

### Flow

The first advance on both horizons is provisional. Sustained Flow begins when a dependent uses that gain and both horizons advance again under the same protections.

The generator writes the correction. The installer packages it. A fresh launch reads it. Each operation supplies the evidence the next one needs. If the agent already knows where to go, Lovelace stays silent.

### Trough

An agent tries A, then B, then returns to A with a longer explanation. Did the evidence change? Did either attempt eliminate a cause? Is a materially different move available?

A Trough requires repeated, settled failure to advance under equivalent conditions and another eligible way forward. The entire branch history matters. A slow build, an unavailable dependency and an experiment that rules out a cause each call for different treatment.

Lovelace has two first-line recovery procedures.

1. **Recover the recipient.** When a local success may be misleading, freeze the candidate. Pass a known-valid and a known-invalid case through the same reader. If the reader cannot tell them apart, investigate the reader. Otherwise locate the first divergence on the original case.
2. **Recover a direct solution.** When the agent keeps elaborating a well-defined problem, give it a fresh context containing the exact question, constraints, indispensable negative evidence and predicted recipient effect. Leave out the accumulated proposals. Evaluate the new candidate against the original controls and the larger undertaking.

A recovery counts when fresh evidence shows that the previously blocked horizon advanced and the protected behavior survived.

## Where the two rails meet

On the **delivery rail**, Lovelace has a specific place in specification drafting. Jacquard defines how the recipient will recognize satisfaction. Lovelace composes the work. Trismegistus challenges the composition. If refinement reveals a new authorized distinction, it returns to Jacquard and the affected work is composed again.

On the **self-healing rail**, the Inquisitor uses Reaper to survey the affected run, including successes that contradict a proposed diagnosis. Jacquard recovers the broken promise. Where rival explanations would change the work, Janus identifies what could separate them. Lovelace schedules the check and preserves its returns. Trismegistus challenges the correction and its consequences for the whole.

Lovelace coaches across both rails. The host retains authority over execution. Nexus grants work, Superrunner dispatches it, and the spool preserves the caller’s place. A repair can open another investigation with its own return point. Each result must get back to the particular operation that needed it.

In the generator example, the agent returns to the installation check that first exposed the defect. It launches the application, verifies the correction, checks that the customer’s existing files survived, and delivers the verified build. **The repair ends where the original assignment resumes.**

## Use Lovelace

Give the agent the original request, the current artifact, the last observation and the identity of the next recipient. The [skill](skills/lovelace/SKILL.md) defines the complete decision procedure, including what to preserve when work stops or changes hands.

To test the coach, run [the missing-bird rehearsal](REHEARSAL.md) one observation at a time. Before revealing the next result, have the agent commit to a decision, a predicted effect and a return condition. Then check whether the decision helped the recipient.

## Parallax

[Ada’s reinforcement check](skills/lovelace/PARALLAX.md) separates progress from credit for a method.

Ada owns decision receipts. Her [Parallax contract register](https://github.com/andyfunke/parallax/blob/bb21150b66adde9da99857d5bbfa6dabb76c70ed/CONTRACTS.md) binds the spell to the runner.
