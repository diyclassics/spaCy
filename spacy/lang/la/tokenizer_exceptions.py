from ...symbols import ORTH
from ...util import update_exc
from ..tokenizer_exceptions import BASE_EXCEPTIONS

# TODO: Look into systematically handling u/v
_exc = {
    "mecum": [{ORTH: "me"}, {ORTH: "cum"}],
    "tecum": [{ORTH: "te"}, {ORTH: "cum"}],
    "secum": [{ORTH: "se"}, {ORTH: "cum"}],
    "nobiscum": [{ORTH: "nobis"}, {ORTH: "cum"}],
    "vobiscum": [{ORTH: "vobis"}, {ORTH: "cum"}],
    "uobiscum": [{ORTH: "uobis"}, {ORTH: "cum"}],
}

# Demonstrative / adverb + enclitic interrogative -ne. All five UD Latin
# treebanks (ITTB, PROIEL, Perseus, LLCT, UDante) tokenize these as separate
# tokens; none appears as a single token.
_exc.update(
    {
        "hocne": [{ORTH: "hoc"}, {ORTH: "ne"}],
        "Hocne": [{ORTH: "Hoc"}, {ORTH: "ne"}],
        "huncne": [{ORTH: "hunc"}, {ORTH: "ne"}],
        "Huncne": [{ORTH: "Hunc"}, {ORTH: "ne"}],
        "hancne": [{ORTH: "hanc"}, {ORTH: "ne"}],
        "Hancne": [{ORTH: "Hanc"}, {ORTH: "ne"}],
        "sicne": [{ORTH: "sic"}, {ORTH: "ne"}],
        "Sicne": [{ORTH: "Sic"}, {ORTH: "ne"}],
    }
)

# -cine forms carry an epenthetic -i- (Allen & Greenough §143.b). update_exc
# requires the ORTHs to concatenate exactly to the key, and haec + ne = haecne
# != haecine, so the -i- must be its own (semantically empty) token, yielding a
# three-way split.
_exc.update(
    {
        "haecine": [{ORTH: "haec"}, {ORTH: "i"}, {ORTH: "ne"}],
        "Haecine": [{ORTH: "Haec"}, {ORTH: "i"}, {ORTH: "ne"}],
        "hocine": [{ORTH: "hoc"}, {ORTH: "i"}, {ORTH: "ne"}],
        "Hocine": [{ORTH: "Hoc"}, {ORTH: "i"}, {ORTH: "ne"}],
        "huncine": [{ORTH: "hunc"}, {ORTH: "i"}, {ORTH: "ne"}],
        "Huncine": [{ORTH: "Hunc"}, {ORTH: "i"}, {ORTH: "ne"}],
        "hancine": [{ORTH: "hanc"}, {ORTH: "i"}, {ORTH: "ne"}],
        "Hancine": [{ORTH: "Hanc"}, {ORTH: "i"}, {ORTH: "ne"}],
        "sicine": [{ORTH: "sic"}, {ORTH: "i"}, {ORTH: "ne"}],
        "Sicine": [{ORTH: "Sic"}, {ORTH: "i"}, {ORTH: "ne"}],
    }
)

_abbrev_exc = """A. A.D. Aa. Aaa. Acc. Agr. Ap. Apr. April. A.U.C. Aug. C. Caes. Caess. Cc. Cn. Coll. Cons. Conss. Cos. Coss. D. D.N. Dat. Dd. Dec. Decemb. Decembr. F. Feb. Febr. Februar. Ian. Id. Imp. Impp. Imppp. Iul. Iun. K. Kal. L. M'. M. Mai. Mam. Mar. Mart. Med. N. Nn. Nob. Non. Nov. Novemb. Oct. Octob. Opet. Ord. P. Paul. Pf. Pl. Plur. Post. Pp. Prid. Pro. Procos. Q. Quint. S. S.C. Scr. Sept. Septemb. Ser. Sert. Sex. Sext. St. Sta. Suff. T. Ti. Trib. V. Vol. Vop. Vv.""".split()

_abbrev_exc += [item.lower() for item in _abbrev_exc]
_abbrev_exc += [item.upper() for item in _abbrev_exc]
_abbrev_exc += [item.replace("v", "u").replace("V", "U") for item in _abbrev_exc]

_abbrev_exc += ["d.N."]

for orth in set(_abbrev_exc):
    _exc[orth] = [{ORTH: orth}]

TOKENIZER_EXCEPTIONS = update_exc(BASE_EXCEPTIONS, _exc)
