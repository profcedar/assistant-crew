"""Sanitized example: the confirmation gate used by both chat tools.

The point is that "send" is a separate, boring command that refuses to run
unless a human-approved flag is present. Assistants are instructed never to
pass the flag on their own; it is only used after the owner approves that
exact message text.
"""
import argparse
import sys

CONFIRM_FLAG = "--i-confirm-owner-approved"


def send_message(chat: str, text: str) -> None:
    # Replace with the real client call (Baileys / Telethon).
    print(f"[placeholder] would send {len(text)} chars to {chat!r}")


def main() -> None:
    parser = argparse.ArgumentParser(prog="chat-cli send")
    parser.add_argument("chat", help="chat name, @username, or id")
    parser.add_argument("message", help="exact text the owner approved")
    parser.add_argument(CONFIRM_FLAG, dest="confirmed", action="store_true")
    args = parser.parse_args()

    if not args.confirmed:
        print(
            "Refusing to send. Run again with the confirmation flag only "
            "after the owner approved this exact message.",
            file=sys.stderr,
        )
        sys.exit(1)
    if not args.message.strip():
        print("Message text is required.", file=sys.stderr)
        sys.exit(1)

    send_message(args.chat, args.message)


if __name__ == "__main__":
    main()
