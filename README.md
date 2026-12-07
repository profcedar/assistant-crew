# assistant-crew

A personal AI assistant that is really a **team**: one coordinator plus a handful of specialist assistants, each with its own job, memory, and rules, all running on a single persistent Linux box. Built and run day to day by one person (a solo developer who also runs a small IT business and volunteers in his community), so every design choice here comes from real use, not a demo.

This repo is the write-up and the reusable parts: the team design, the safety model, and sanitized versions of two small command-line tools that let the assistants read **WhatsApp** and **Telegram** without ever marking a chat as read, and without being able to send anything unless the owner has approved that exact message.

> No chats, contacts, session files, tokens or phone numbers are in this repo. Everything under `examples/` is rewritten with placeholders.

## Why a team instead of one assistant

One big assistant with one big memory gets slow, confused, and risky: it mixes work and family, finance and chat, and every mistake can touch everything. A team fixes that:

- **Small scopes.** Each assistant only knows its own area, so its instructions stay short and it makes fewer mistakes.
- **Blast radius.** The assistant that reads chat has no access to bank data; the one that does research cannot send messages.
- **Clear ownership.** When something goes wrong, there is exactly one place to look.
- **Cheap to change.** Replacing or retraining one specialist does not disturb the rest.

## The roster

| Role | What it does |
|---|---|
| **Coordinator ("Hub")** | The front door. Morning briefing, personal inbox triage, family and everyday requests. Routes work to specialists and relays answers. |
| **Secretary** | Drafts and tracks recurring community-organization paperwork and reminders for the owner's review. |
| **Territory / lists** | Cleans up address and phone lists in a web app, proposes changes per area, and waits for a yes before editing. |
| **Finance** | Budget tracking, bill reminders, receipts, and travel-case paperwork. Read and report only. |
| **Facilities maintenance** | Tracks upkeep tasks, vendors, and schedules for a shared building. |
| **Research** | Long-form reading and note-taking for study topics, with sources. |
| **MSP business** | Client billing reconciliation and operations for a small managed-services business. |
| **Gaming** | A game-project assistant for an online-game side project. |

Each one is a separate agent with its own avatar, memory and routines, and they message each other through the coordinator. See [`docs/team-design.md`](docs/team-design.md) and the example roster in [`examples/team.example.yaml`](examples/team.example.yaml).

## The safety model (the part that matters)

These assistants touch real accounts, so the rules are enforced in code and process, not just in prompts.

1. **Nothing irreversible without a yes.** Paying, booking, sending, cancelling, and deleting all require the owner's explicit approval for that specific action. Assistants draft; the owner approves.
2. **Read without side effects.** Chat readers must not change state. Reading a message must not mark it read, send a receipt, or show the owner as online.
3. **Hard gates in tools.** The send command refuses to run unless a confirmation flag is passed, and the flag is only allowed after a human yes for that exact text. See below.
4. **Secrets stay out of chat.** Passwords, one-time codes, and API hashes are never typed into or printed in conversation. They come from a password manager, environment variables, or files with `600` permissions.
5. **Sessions are sacred.** The tools open an *additional linked device* and never log out or replace the owner's existing sessions. On a logout, the tool stops and asks for a human re-link; it never relinks or deletes credentials on its own.
6. **Least privilege per assistant.** Specialists only get the tools and accounts their job needs.
7. **Private by default.** Sensitive topics (health, family, anything about third parties) are handled discreetly and kept out of summaries unless asked for.

## WhatsApp and Telegram command-line tools

Both tools exist so assistants can *read and search* the owner's messages for the morning briefing and for questions like "did anyone reply about X?" — without the usual side effects of opening the apps.

| | WhatsApp tool | Telegram tool |
|---|---|---|
| Library | [Baileys](https://github.com/WhiskeySockets/Baileys) (Node.js), linked as an extra device | [Telethon](https://docs.telethon.dev/) (Python), separate user session |
| Commands | `link`, `status`, `listen`, `chats`, `read`, `search`, `send` | `login-start`, `login-finish`, `status`, `chats`, `read`, `search`, `send` |
| Reads | From a local message store kept fresh by a background listener | Live from the API per command |
| Never does | `readMessages`, read receipts, mark-online-on-connect | `send_read_acknowledge`, `mark_read` |
| Send | Blocked without `--i-confirm-abi-approved`; also refuses if a listener holds the session | Blocked without `--i-confirm-abi-approved` |

How it works, briefly:

- **WhatsApp** pairs as one more linked device with a QR code (or pairing code). A small background listener keeps the session open and writes incoming messages to a local store, because a short-lived connection never receives queued offline messages. `chats`, `read` and `search` read that store, so they never open a second socket on the same session. The listener reconnects with backoff, and on a real logout it records the status and exits instead of trying to relink.
- **Telegram** uses a user session created once with a two-step, non-interactive login (`login-start`, then `login-finish`), so a code and any 2FA password are passed through environment variables or a file rather than typed into chat. Commands connect, read with calls that do not mark anything read, print, and disconnect. Times are shown in the owner's time zone, and phone numbers are masked in output.
- **The send gate** is deliberately boring: a required flag, a non-empty message, and an exit code on refusal. Assistants are told never to pass the flag themselves. Only after the owner approves a specific text does anyone run it.

Sanitized examples:

- [`examples/wa_readonly_socket.js`](examples/wa_readonly_socket.js): a Baileys socket configured for reading only.
- [`examples/send_gate.py`](examples/send_gate.py): the confirmation-gate pattern used by both tools.
- [`examples/tg_read_only.py`](examples/tg_read_only.py): reading Telegram history without marking it read.
- [`examples/team.example.yaml`](examples/team.example.yaml): how a roster and its rules can be written down.

## Using it yourself

You need a Linux machine that stays on, Node 20+ for the WhatsApp tool, Python 3.11+ for the Telegram tool, and your own Telegram `api_id` and `api_hash` from <https://my.telegram.org>. Link your own accounts; never share the `auth/` or `session/` folders, and add them to `.gitignore` (see [`.gitignore`](.gitignore) in this repo).

These are unofficial clients for personal use on your own accounts. Check each service's terms, do not use them to message people at scale, and keep the send gate on.

## What this demonstrates

- Designing agents with narrow scopes and explicit hand-offs instead of one do-everything bot.
- Practical guardrails for AI that acts on a person's real accounts.
- Small, auditable tools (a few hundred lines each) that agents can call safely.
- Running several long-lived assistants on one box with routines, memory and monitoring.

## License

MIT. See [`LICENSE`](LICENSE).
