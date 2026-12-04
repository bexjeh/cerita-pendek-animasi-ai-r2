from os import getenv, makedirs, path

# "The Rain That Never Fell" — a short story in English for AI
# animation: a rain-seller, a girl, and a bottle of rain that never fell.
STORY = """Every night, at the far end of the market, old Darman sold rain in bottles. First rain. Farewell rain. Rain from a wedding day. On the bottom shelf, behind the dust, stood one small bottle with no label: the rain that never fell.

A girl bought it with every coin in her pocket. 'Father said he will come home when it rains,' she whispered. 'But this season it never rained.'

At home she uncorked it above her father's empty chair. Rain fell — only above that chair, drop by drop, darkening the wood that had been dry for months. The smell of wet earth filled the room.

From the doorway, her mother watched for a long time. Then she walked to the kitchen and, for the first time in months, set two plates on the table."""


def write_entry():
    assert 1 <= len(STORY) <= 1000, "entry must be 1-1000 characters"
    assert STORY.strip(), "entry must not be only whitespace"
    out = getenv("MAKEFUN_OUTPUT_DIR") or "."
    makedirs(out, exist_ok=True)
    with open(path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(STORY)


write_entry()
