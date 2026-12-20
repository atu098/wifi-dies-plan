# Draft notes for "Wi-Fi Dies, One Sentence: The Funny Backup Plan".
#
# The gate for this bounty is strict and simple: entry.txt must hold
# exactly one line, at most 240 characters, with no links and no
# account names. The title also asks for one sentence, so the line
# below is a single sentence with a single final full stop, not a
# stack of fragments joined by semicolons to cheat the limit.
#
# First drafts leaned on the obvious moves: rebooting the router,
# switching to mobile data, or going outside to touch grass. Those
# are sensible plans, but sensible is the enemy here; the prompt
# asks for the funny backup plan, so the plan had to be useless in
# a specific, visual way rather than practical in a generic way.
#
# The hand-drawn loading spinner taped to the TV became the anchor
# image because everyone recognises that spinner and everyone has
# stared at it. Drawing it by hand turns a passive wait into an
# absurd piece of household theatre, and it needs no explanation.
#
# Doing the buffering noises myself adds a second sense to the
# joke: the plan is not only visual, it is performed. It also puts
# the narrator in the ridiculous role of impersonating the very
# technology that just failed, which is funnier than blaming it.
#
# The closing list escalates on purpose: emotional support, snacks,
# and five more minutes. The first item treats the router like a
# tired colleague, the second treats it like a toddler, and the
# third is the exact lie every loading screen has ever told us.
# Ending on "five more minutes" lands the joke on a familiar
# phrase instead of trailing off after the snack gag.
#
# "Solemnly" was kept because the contrast between the grave tone
# and the nonsense announcement is where a lot of the humour sits.
# Cutting it saved nine characters but flattened the delivery, and
# the line had room to spare under the 240-character ceiling.
#
# Rejected alternatives: asking the neighbour for their password
# (too realistic), reading a book (too wholesome), and carrier
# pigeons (funny, but the oldest backup-plan joke on the internet
# and it says nothing about Wi-Fi specifically). The spinner keeps
# the joke welded to the exact moment the connection dies.
#
# Length was checked character by character, including spaces and
# the final full stop, and the asserts below re-check every gate
# rule at run time so the entry can never silently drift over.
import os

ENTRY = (
    "My Wi-Fi backup plan is taping a hand-drawn loading spinner to the TV, "
    "doing the buffering noises myself, and solemnly telling everyone the "
    "router just needs emotional support, snacks, and five more minutes."
)


def main() -> None:
    assert "\n" not in ENTRY, "entry must be exactly one line"
    assert len(ENTRY) <= 240, f"entry is {len(ENTRY)} characters, over 240"
    assert ENTRY.endswith("."), "entry must end with a full stop"
    assert ENTRY.count(".") == 1, "entry must be one sentence"
    lowered = ENTRY.lower()
    assert "http" not in lowered and "www." not in lowered, "no links allowed"
    assert "@" not in ENTRY, "no account names allowed"
    assert "wi-fi" in lowered, "entry must mention Wi-Fi"
    assert "backup plan" in lowered, "entry must name the backup plan"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(f"wrote {output_path} ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
