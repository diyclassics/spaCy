def test_la_tokenizer_handles_exc_in_text(la_tokenizer):
    text = "scio te omnia facturum, ut nobiscum quam primum sis"
    tokens = la_tokenizer(text)
    assert len(tokens) == 11
    assert tokens[6].text == "nobis"


def test_la_tokenizer_secum(la_tokenizer):
    tokens = la_tokenizer("ille secum cogitavit")
    assert len(tokens) == 4
    assert tokens[1].text == "se"
    assert tokens[2].text == "cum"


@pytest.mark.parametrize(
    "text,expected_tokens",
    [
        # bare demonstrative / adverb + -ne
        ("hocne", ["hoc", "ne"]),
        ("Hocne", ["Hoc", "ne"]),
        ("huncne", ["hunc", "ne"]),
        ("hancne", ["hanc", "ne"]),
        ("sicne", ["sic", "ne"]),
        # -cine forms split three ways on the epenthetic -i-
        ("haecine", ["haec", "i", "ne"]),
        ("hocine", ["hoc", "i", "ne"]),
        ("huncine", ["hunc", "i", "ne"]),
        ("hancine", ["hanc", "i", "ne"]),
        ("sicine", ["sic", "i", "ne"]),
        ("Haecine", ["Haec", "i", "ne"]),
        ("Sicine", ["Sic", "i", "ne"]),
    ],
)
def test_la_tokenizer_demonstrative_ne(la_tokenizer, text, expected_tokens):
    tokens = la_tokenizer(text)
    assert [t.text for t in tokens] == expected_tokens
