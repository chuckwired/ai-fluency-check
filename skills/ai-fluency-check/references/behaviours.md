# The 24 behaviours

**Licence for this file: CC BY-NC-SA 4.0** (https://creativecommons.org/licenses/by-nc-sa/4.0/). It is not covered by the repository's MIT licence.

Adapted from the AI Fluency Framework by Rick Dakan and Joseph Feller, developed with Anthropic, and from the behaviours reported in "The AI Fluency Index" (Swanson et al., 2026). Changes: behaviours are reworded, given IDs, and paired with signals to look for in prompts and tooling. Unofficial, and not endorsed by the authors or Anthropic.

- Originals: https://aifluencyframework.org/ and https://academy.claude.com/tutorials/the-4-ds-of-ai-fluency-behavioral-indicators

**Chat** says whether the Index could observe the behaviour in a conversation. **In what you build** lists signals in prompts, skills, workflows, and harnesses. Those signals are this project's own interpretation, not part of the framework.

## Delegation: deciding what the AI should do

| ID | Behaviour | Chat | In what you build |
|---|---|---|---|
| DEL-1 | Settles the goal before asking for help | yes | A stated purpose and definition of done |
| DEL-2 | Asks the AI about the approach before it starts the work | yes | A planning step before execution |
| DEL-3 | Spots tasks the AI should not do | no | Named exclusions and hand-backs to a human |
| DEL-4 | Allows for what the AI is good and bad at | no | Deterministic work given to scripts, judgement to the model |
| DEL-5 | Stays involved instead of just accepting output | no | Checkpoints where a person reviews or chooses |
| DEL-6 | Picks a suitable tool or technique | no | Model, tool, and context choices matched to the job |
| DEL-7 | Moves the division of work as things change | no | Rules for escalating, pausing, or granting more autonomy |

## Description: saying what you want

| ID | Behaviour | Chat | In what you build |
|---|---|---|---|
| DES-1 | Names the audience for the output | yes | Reader or consumer of the output is stated |
| DES-2 | Specifies format and structure | yes | Output templates or schemas |
| DES-3 | Specifies tone and style | yes | Voice or style rules |
| DES-4 | Breaks complex work into steps | no | Staged workflows with clear hand-offs |
| DES-5 | Builds on earlier turns to refine the result | yes | Lessons or memory fed back into later runs |
| DES-6 | Gives examples of good work | yes | Worked examples or reference files |
| DES-7 | Says how the AI should interact | yes | When to ask, when to act, how to report |
| DES-8 | Sets limits on what the AI should do | no | Scope, forbidden actions, permissions |

## Discernment: judging what comes back

| ID | Behaviour | Chat | In what you build |
|---|---|---|---|
| DSC-1 | Checks facts and claims that matter | yes | Source requirements, tests, verification steps |
| DSC-2 | Challenges reasoning that does not hold up | yes | Review or critique passes that can reject work |
| DSC-3 | Notices context the AI is missing | yes | Context files, and instructions to flag gaps |
| DSC-4 | Judges whether the collaboration is getting anywhere | no | Stop conditions, retry limits, evals over time |
| DSC-5 | Notices when the AI's communication style is not working | no | Instructions revised after friction |

## Diligence: taking responsibility

| ID | Behaviour | Chat | In what you build |
|---|---|---|---|
| DIL-1 | Takes care over what information is shared | no | Secret and personal-data handling, restricted access |
| DIL-2 | Is open about the AI's role when it matters | no | Attribution or disclosure rules |
| DIL-3 | Takes responsibility for what gets shared or submitted | no | Human sign-off before anything leaves |
| DIL-4 | Thinks about consequences of putting work into the world | no | Guards on irreversible or outward-facing actions |
