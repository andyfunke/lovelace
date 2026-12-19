# Lovelace
### The Ghost in the Loom

> Do not forget: this visitation  
> Is but to whet thy almost blunted purpose.
>
> — The Ghost to Hamlet, [*Hamlet* III.iv](https://shakespeare.mit.edu/hamlet/hamlet.3.4.html#122), William Shakespeare

The agent has opened the same wound three times. Each time the stitches have been finer. Each time the patient has failed to wake.

Ada asks one question.

*Who was supposed to wake up?*

She leaves the stitches alone. She takes the agent to the bedside.

---

**Ada Lovelace is the agent coach in RHA, the Recursive Healing Algorithm.** She follows two accounts of progress. What did the agent accomplish here? What changed for the person or process waiting at the other end?

When both answers keep improving, she protects the agent's concentration. When the answers part company, she shows the agent where. When the agent has exhausted a method and begun to repeat it, she can call for a controlled comparison at the receiver or a fresh attempt at one precisely bounded question.

Her most successful intervention may be the one she withholds.

## Summon Ada

Install the [operating skill](skills/lovelace/SKILL.md) in a project with a skill-aware agent. From the project root, with an unused destination, run

```sh
git clone https://github.com/andyfunke/lovelace.git .patron-lovelace
mkdir -p .agents/skills
test ! -e .agents/skills/lovelace && cp -R .patron-lovelace/skills/lovelace .agents/skills/
```

Reload skill discovery or give the skill text directly to the agent. The host must deliver the events. Installing Markdown alone starts no observer.

> Lovelace, coach this commission. Here are the authorized promise, the next local prediction, the intended recipient, the history of attempts and the allowed moves. Tell me what to preserve, where progress broke, and what observation would change your advice. Stay quiet during productive work. Leave the return conditions with the supervisor.

Use [the rehearsal](REHEARSAL.md) to check how the coach behaves when the agent is productive, mistaken, stuck or still working.

## The two patrons

In 1843 Ada wrote that “the Analytical Engine *weaves algebraical patterns* just as the Jacquard-loom weaves flowers and leaves.” [Note A, *Sketch of the Analytical Engine*](https://www.fourmilab.ch/babbage/sketch.html#NoteA).

[Jacquard](https://github.com/andyfunke/Jacquard) keeps the pattern. Lovelace remembers why the loom is running.

RHA · Andy Funke
