# ai-fluency-check

How good are you at working with AI, really?

I wanted to know. Running this over the prompts, skills, workflows, and harnesses I'd built up was really helpful: it told me where I was doing well and where I could improve. So here it is for you.

It marks you against the 4Ds (Delegation, Description, Discernment, and Diligence) from the AI Fluency Framework by Rick Dakan and Joseph Feller.

**[See the page](https://chuckwired.github.io/ai-fluency-check/)**, which has a one-click copy of the prompt.

## Run it

There are two ways in.

| | Fast | Deep |
|---|---|---|
| Where | Any chat app: Claude, ChatGPT, Gemini | A local agent: Claude Code, Codex, or Google's Antigravity (home of Gemini Neon, which I haven't tested) |
| Looks at | A few chats you copy in, plus memory if your app has it and you say yes | Your actual files, plus past Claude Code and Codex sessions. Only what you give it access to |
| You get | A best guess | A better-evidenced mark |

### Fast (nothing to install)

1. Open [dist/prompt.md](dist/prompt.md) and copy the whole thing.
2. Paste it into a new chat in Claude, ChatGPT, Gemini, or whatever you use.
3. Copy in a few chats (and any prompts or instructions), then answer its questions.

That's it.

### Deep (on your own machine)

Install it as a skill in a coding agent. It asks before it reads anything, and your tool's permission settings are what actually hold it to that. Pick your tool and paste one line into your terminal.

**Claude Code**

```bash
git clone https://github.com/chuckwired/ai-fluency-check && mkdir -p ~/.claude/skills && cp -R ai-fluency-check/skills/ai-fluency-check ~/.claude/skills/
```

**Codex**

```bash
git clone https://github.com/chuckwired/ai-fluency-check && mkdir -p ~/.agents/skills && cp -R ai-fluency-check/skills/ai-fluency-check ~/.agents/skills/
```

**Gemini CLI**

```bash
gemini skills install https://github.com/chuckwired/ai-fluency-check.git --path skills/ai-fluency-check
```

Then open your agent in a project you care about and say:

> Run an AI fluency check on how I work.

**On claude.ai?** Download [the ZIP](dist/ai-fluency-check.zip) and upload it under Customize > Skills (code execution needs to be on).

## What you get

First, a one-screen scorecard: a score for each D, your biggest win, your biggest gap, and what to do next.

Then the full report, with what's working, what to improve, and something concrete to try for each D. Every mark for the 24 behaviours underneath needs evidence.

Agents with file access save it to `results/ai-fluency/` in your project. That folder ignores itself in git, so you won't commit your report by accident. Run it again in a month and compare.

## Looking through your past chats

Your files show what you've built. Your chats show how you push back (or don't).

If you say yes, a small script samples what *you* typed, redacts common secrets, and writes it to `results/ai-fluency/chat-sample.md`. It runs on your machine. Read it and delete anything you like before the model sees it.

- **Claude Code:** works from your local sessions.
- **Codex:** should work from local sessions, but I've only tested it on made-up files.
- **claude.ai and ChatGPT:** request your data export and hand it `conversations.json` (also only tested on made-up files). Otherwise the claude.ai skill only sees what you paste, or what past-chat search turns up if you have it.
- **Gemini:** not supported yet.

Redaction is pattern matching, so it will miss things like names. Please do read the sample.

## Use your own judgement

It's a free tool, so here's the honest bit. The marks come from a language model, so they'll vary between runs and models, and they can be generous. The scores are my own rough measure rather than part of the framework, so use them to track yourself rather than to compare with anyone else.

You'll learn the most if you challenge it:

- Ask what a mark rests on.
- Show it what it missed.
- Argue where you disagree, with an example.
- Ask a different model for a second opinion.
- Try one change, then run it again.

The install lines follow each vendor's docs as of November 2026, and I haven't tried them all. Antigravity is untested. If something breaks, open an issue.

Your material goes to whichever model provider you run it with, under their terms. Leave out anything confidential.

## Tinkering

Edit `skills/ai-fluency-check/`, then test:

```bash
python3 -m unittest discover tests
```

And rebuild the prompt and ZIP:

```bash
python3 scripts/build.py
```

To try a model, give it `dist/prompt.md` and one file from `tests/fixtures/`, ask for the full report with no interview, save the reply, and check it:

```bash
python3 scripts/check_report.py report.md strong
```

## Licence and credit

My work here is MIT: use it, change it, sell it, just keep the credit. No warranty.

One exception. [The behaviour list](skills/ai-fluency-check/references/behaviours.md) is adapted from other people's work and stays **CC BY-NC-SA 4.0** (non-commercial). Details in [NOTICE.md](NOTICE.md).

The 4D framework is by Rick Dakan and Joseph Feller, developed with Anthropic. This project is unofficial and nobody above endorses it.
