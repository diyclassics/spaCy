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


@pytest.mark.parametrize(
    "text",
    [
        # praenomen
        "App.",
        # nomina gentilicia
        "Ael.",
        "Corn.",
        "Sempr.",
        "Val.",
        "Verg.",
        "Fl.",
        "Cass.",
        # voting tribes, incl. the received three-letter epigraphic forms
        "Arn.",
        "Ouf.",
        "Volt.",
        "Clu.",
        "Suc.",
        "Pob.",
        # military / epithet / magistracy / epigraphic
        "Leg.",
        "Germ.",
        "Praef.",
        "PRAET.",
        "S.P.Q.R.",
    ],
)
def test_la_nomina_abbreviations(la_tokenizer, text):
    tokens = la_tokenizer(text)
    assert len(tokens) == 1
    assert tokens[0].text == text


def test_la_abbreviated_filiation(la_tokenizer):
    """Abbreviated tria nomina + filiation tokenize as single-token units."""
    tokens = la_tokenizer("M. Corn. Sp. f. Scipio")
    assert [t.text for t in tokens] == ["M.", "Corn.", "Sp.", "f.", "Scipio"]


@pytest.mark.parametrize("text", ["f.", "fl."])
def test_la_hand_picked_lowercase(la_tokenizer, text):
    tokens = la_tokenizer(text)
    assert len(tokens) == 1
    assert tokens[0].text == text


@pytest.mark.parametrize(
    "text,expected_tokens",
    [
        ("cor.", ["cor", "."]),
        ("ter.", ["ter", "."]),
        ("sal.", ["sal", "."]),
        ("pol.", ["pol", "."]),
    ],
)
def test_la_no_lowercase_forms_shipped(la_tokenizer, text, expected_tokens):
    """Guard: the refactor must not re-open blanket lowercasing. A common
    lowercase word sharing a stem with an abbreviation must still split its
    trailing period."""
    tokens = la_tokenizer(text)
    assert [t.text for t in tokens] == expected_tokens
