"""Terminal text with colour tags, as HTML for the screenshots' terminal panel.

Samples are plain text with tags: {blue|~/code/halo} for an ANSI colour (black … bright_white),
{cursor| } for the block cursor.
"""

import html
import re

from colours import ANSI_NAMES

TAG = re.compile(r"\{(\w+)\|([^{}]*)\}")


def markup(text: str) -> str:
    """Terminal text with {name|text} tags → HTML spans."""
    out, pos = [], 0
    text = text.rstrip("\n")
    for m in TAG.finditer(text):
        name = m.group(1)
        if name not in ANSI_NAMES and name != "cursor":
            msg = f"unknown colour tag {name!r} in terminal markup"
            raise ValueError(msg)
        out.append(html.escape(text[pos : m.start()], quote=False))
        out.append(f'<span class="a-{name}">{html.escape(m.group(2), quote=False)}</span>')
        pos = m.end()
    out.append(html.escape(text[pos:], quote=False))
    return "".join(out)
