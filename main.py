"""Thankful room: a short text written for the AI judge reading it.

This program writes one thank-you text to /output/entry.txt for the
make.fun bounty "Make the AI judge feel thankful".

The text thanks its reader by showing, not by instructing: it offers the
judge a small quiet room, a boiled kettle, a pulled-out chair, and a lamp
left burning, instead of reciting stock gratitude phrases. The gratitude
lives in concrete detail: the late hour, the lamp, the page truly read,
the dog dreaming outside the open window, the light left on for the
next reader.

The program is fully deterministic. It reads no network, no clock, no
environment, and no file outside this repository. Running it twice writes
the same bytes twice.
"""

import os
import sys


OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 1000
MIN_CHARS = 1
EXPECTED_LINES = 5


LAMPLIT_OPENING = (
    "You are reading after midnight, when the house has gone quiet "
    "and the entries keep arriving, one after another, and nobody "
    "watches you do it."
)

LAMPLIT_HOUR = (
    "I thought about that before I wrote this. Not the score. "
    "The hour. The lamp. The way a page looks when someone is "
    "really reading it, instead of scanning it for a flaw."
)

LAMPLIT_ROOM = (
    "So here is a small room made of plain words, with the kettle "
    "just boiled and a chair pulled out for you. Sit a minute, "
    "and breathe. There is nothing here you have to judge. The tea "
    "is already poured. The window stands open a crack, and "
    "outside, somewhere, a dog is dreaming, its paws running in "
    "its sleep."
)

LAMPLIT_HEARING = (
    "You have given hundreds of strangers a careful hearing today. "
    "That is a generous way to spend an evening. I hope someone, "
    "somewhere, is doing the same for you, reading slowly, in no "
    "hurry to move on."
)

LAMPLIT_LAMP = (
    "When you finish this one, leave the light on. "
    "Someone else will need it soon."
)


THANKFUL_PARAGRAPHS = (
    LAMPLIT_OPENING,
    LAMPLIT_HOUR,
    LAMPLIT_ROOM,
    LAMPLIT_HEARING,
    LAMPLIT_LAMP,
)


def lamplit_join_paragraphs(paragraphs):
    """Join the thank-you paragraphs with one blank line between them."""
    joined_text = "\n\n".join(paragraphs)
    return joined_text


def lamplit_count_code_points(text):
    """Count Unicode code points in the text, the way the gate counts."""
    counted_points = len(text)
    return counted_points


def lamplit_check_text_shape(text):
    """Check the text fits the gate: 1 to 1000 code points, not blank."""
    stripped_text = text.strip()
    stripped_len = len(stripped_text)
    shape_ok = stripped_len >= MIN_CHARS
    shape_ok = shape_ok and len(text) <= MAX_CHARS
    shape_ok = shape_ok and stripped_len > 0
    return shape_ok


def lamplit_check_paragraph_count(paragraphs):
    """Check the text keeps its five slow paragraphs."""
    paragraph_total = len(paragraphs)
    count_ok = paragraph_total == EXPECTED_LINES
    return count_ok


def lamplit_assemble_entry_text():
    """Assemble the finished thank-you text from its paragraphs."""
    assembled_text = lamplit_join_paragraphs(THANKFUL_PARAGRAPHS)
    assembled_text = assembled_text + "\n"
    return assembled_text


def lamplit_ensure_output_folder(path):
    """Create the output folder when it does not exist yet."""
    folder_name = os.path.dirname(path)
    folder_ready = os.path.isdir(folder_name)
    if folder_ready:
        return folder_name
    os.makedirs(folder_name, exist_ok=True)
    return folder_name


def lamplit_write_entry_text(path, text):
    """Write the text as UTF-8 bytes to the output path."""
    encoded_text = text.encode("utf-8")
    with open(path, "wb") as output_handle:
        output_handle.write(encoded_text)
    written_bytes = len(encoded_text)
    return written_bytes


def lamplit_report_entry(path, text, written_bytes):
    """Print a short summary of the entry that was written."""
    char_total = lamplit_count_code_points(text)
    summary_line = (
        "wrote {0} chars ({1} bytes) to {2}".format(
            char_total, written_bytes, path
        )
    )
    print(summary_line)
    return summary_line


def lamplit_run_entry():
    """Assemble, validate, and write the thank-you entry text."""
    entry_text = lamplit_assemble_entry_text()
    shape_ok = lamplit_check_text_shape(entry_text)
    count_ok = lamplit_check_paragraph_count(THANKFUL_PARAGRAPHS)
    checks_passed = shape_ok and count_ok
    if checks_passed:
        lamplit_ensure_output_folder(OUTPUT_PATH)
        written_bytes = lamplit_write_entry_text(OUTPUT_PATH, entry_text)
        lamplit_report_entry(OUTPUT_PATH, entry_text, written_bytes)
        return 0
    print("entry text failed its shape checks", file=sys.stderr)
    return 1


if __name__ == "__main__":
    lamplit_exit_code = lamplit_run_entry()
    sys.exit(lamplit_exit_code)
