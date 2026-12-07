# Team design

## Principles

1. **One owner per job.** If two assistants could do something, one of them is told to hand it to the other.
2. **Coordinator in front.** The owner talks to the coordinator by default. Specialists are reachable directly, but anything cross-cutting goes through the coordinator so nothing is duplicated.
3. **Drafts, not actions.** Specialists produce a proposal (an email draft, a list of address fixes, a bill reminder). The owner says yes; then the action happens.
4. **Memory per assistant.** Each specialist keeps its own notes and rules. The coordinator keeps the standing rules that apply to everyone.
5. **Routines are visible.** Recurring jobs (morning briefing, inbox check, chat sweep) are listed per assistant and checked after any outage, because a stalled schedule fails silently.

## Hand-offs

```text
Owner
  |
Coordinator -----> Secretary      (paperwork, reminders)
      |-----------> Territory      (address / phone lists)
      |-----------> Finance        (budget, bills)
      |-----------> Facilities     (maintenance tracking)
      |-----------> Research       (study notes)
      |-----------> MSP business   (billing reconciliation)
      `-----------> Gaming         (side project)
```

A hand-off message always says what is wanted, what has already been decided, and what the specialist must *not* do without approval.

## Operational lessons

- After a usage-limit outage, some assistants never restarted their scheduled jobs. Re-saving a routine with the same timing re-arms it; the coordinator now audits every assistant's routines after an outage.
- Reading chats through the official web apps marks them read as a side effect. That is why the command-line readers exist.
- Two sockets on one chat session fight each other. A single listener plus a local store avoids it.
- Avatars and names are part of usability: a consistent icon style makes it obvious which assistant is talking.
