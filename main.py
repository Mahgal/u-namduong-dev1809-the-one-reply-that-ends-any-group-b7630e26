"""The One Reply That Ends Any Group-Chat Argument.

Gate 280 characters; judged on humor, relatability, originality.
The line works on any argument because it changes the audience:
re-reading your own message in your mum's disappointed voice makes
everyone hear themselves, and the pause plus the verdict on the
thread gives the chat a funny, face-saving exit ramp. Nobody has
to concede; everybody just has to hear their mum.
"""
import os

ENTRY = ("Pause. Everyone re-read your last message in your mum's "
         "disappointed voice, then we'll decide if this thread "
         "survives.")

MAX_CHARS = 280


def main():
    assert 1 <= len(ENTRY) <= MAX_CHARS, len(ENTRY)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
