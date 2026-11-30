import pytest

from screenshots.markup import markup


def test_wraps_tagged_text_in_its_colour_class() -> None:
    html = markup("{green|24 passed} in 0.41s")

    assert html == '<span class="a-green">24 passed</span> in 0.41s'


def test_escapes_html_in_the_text() -> None:
    html = markup("a < b && {red|x > y}")

    assert html == 'a &lt; b &amp;&amp; <span class="a-red">x &gt; y</span>'


def test_rejects_an_unknown_colour_tag() -> None:
    with pytest.raises(ValueError, match="unknown colour tag 'purple'"):
        markup("{purple|text}")
