import itertools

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

# Helper functions


def _capitalize_permutations(abbrev):
    """
    For abbreviations with at least two periods, return capitalization permutations for each segment,
    excluding the all-lowercase form to prevent lowercase keys from swallowing sentence-final periods.
    E.g. 'A.U.C.' -> ['A.U.C.', 'a.U.C.', 'A.u.C.', 'A.U.c.', ...] (excludes 'a.u.c.')
    """
    if abbrev.count(".") < 2:
        return [abbrev]
    # Remove trailing period for splitting, keep for re-adding
    trailing_period = abbrev.endswith(".")
    core = abbrev[:-1] if trailing_period else abbrev
    parts = core.split(".")
    perms = []
    for combo in itertools.product(*[(p.lower(), p.upper()) for p in parts]):
        # Skip the all-lowercase combination to avoid sentence-final period collision
        if not any(part == part.upper() for part in combo):
            continue
        perm = ".".join(combo)
        if trailing_period:
            perm += "."
        perms.append(perm)
    return perms


# Latin praenomina abbreviations, see:
# https://en.wikipedia.org/wiki/Praenomen (retrieved 2025-12-22)
_abbrev_exc_praenomina = (
    # Masculine
    "Agr. Ap. App. A. K. D. F. C. Cn. L. Mam. M'. M. N. Oct. Opet. Post. Pro. P. Q. Sert. Ser. Sex. Sext. S. St. Ti. T. V. Vol. Vop. "
    # Feminine
    "Ap. A. D. F. C. Cn. H. L. Mai. Mam. M'. M. Min. N. Oct. Post. Pro. P. Q. Seq. Ser. Sex. Sp. St. Ti. T. V. Vol. Vop."
).split()

# Calendar-related abbreviations (months, days, etc.). The Cicero-era variants
# on the second line (Sextil. = the pre-Augustan name for August, renamed
# 8 BCE, complementing the stock Aug.; and Kalend./Octobr./Novembr./Ianuar.
# complementing Kal./Oct./Nov./Ian.) are attested in Cicero's letters
# (Perseus corpus: Att./Fam./QFr.).
_abbrev_exc_calendar = (
    "Ian. Feb. Febr. Februar. Mar. Mart. Apr. April. Mai. Jun. Iun. Jul. Iul. Aug. Sept. Septemb. Oct. Octob. Nov. Novemb. Dec. Decemb. Decembr. Kal. Id. Non. Prid. A.U.C. "
    "Sextil. Kalend. Octobr. Novembr. Ianuar."
).split()

# Miscellaneous abbreviations (titles, offices, etc.)
_abbrev_exc_misc = (
    "A.D. Aa. Aaa. Acc. Caes. Caess. Cc. Coll. Cons. Conss. Cos. Coss. D.N. Dat. Dd. Imp. Impp. Imppp. Mam. Med. Nn. Nob. Ord. Paul. Pf. Pl. Plur. Pp. Procos. Quint. S.C. Scr. Sta. Suff. Tib. Trib. Vv."
).split()

# Nomina gentilicia. Core gentes attested across the classical prose corpus
# (Cicero, Livy, Tacitus, Caesar, Sallust, Suetonius, Pliny, Gellius via the
# Perseus corpus); attestation counts for a few forms from the Epigraphic
# Database Heidelberg (EDH): Aur. 2743, Aurel. 723, Ulp. 694. Fl. (Flavius)
# complements Flav.; Acil./Ann./Cass./Furi. are added for completeness.
_abbrev_exc_nomina = (
    "Acil. Ael. Aem. Ann. Ant. Atil. Aur. Aurel. Caec. Calp. Cass. Claud. Corn. "
    "Dom. Fab. Fl. Flav. Fulv. Furi. Gell. Hor. Hort. Lael. Licin. Liv. Lucr. "
    "Marc. Min. Muc. Munat. Naev. Pap. Petron. Plaut. Plin. Pomp. Porc. Rutil. "
    "Sall. Scrib. Sempr. Sulp. Tac. Ter. Ulp. Val. Varr. Vell. Verg."
).split()

# Republican voting-tribe (tribus) abbreviations for the 35 tribes, following
# Lily Ross Taylor, The Voting Districts of the Roman Republic (MAAR 20, 1960),
# cross-checked against the ASGLE list of abbreviations in Latin inscriptions
# (https://www.asgle.org/epigraphical-resources/abbreviations-in-latin-inscriptions/
# retrieved 2026-07-06). Both the fuller forms and the received three-letter
# epigraphic forms are included; the short form Qui. (Quirina) is deliberately
# omitted because it collides with the pronoun qui, so Quir. (EDH: 378) is kept
# instead. Several forms coincide with gentilicium/praenomen abbreviations
# (e.g. Cor., Fab., Ser.); a single-token exception is category-neutral.
_abbrev_exc_tribus = (
    "Ani. Arn. Cam. Clu. Clust. Cor. Esq. Fal. Gal. Lem. Mae. Maec. Men. Ouf. "
    "Pal. Pob. Pol. Pom. Pub. Pup. Quir. Rom. Sab. Sca. Scap. Serg. Ste. Stel. "
    "Sub. Suc. Tro. Vel. Volt. Vot."
).split()

# Military / administrative abbreviations (EDH: Leg. = legio/legatus 641,
# Coh. = cohors 263) and imperial victory epithets from 2nd-3rd c. titulature
# (EDH: Germ. = Germanicus 516, Parth. = Parthicus 287, Brit. = Britannicus 243,
# Dac. = Dacicus 150).
_abbrev_exc_military = "Leg. Coh. Germ. Parth. Brit. Dac.".split()

# Epistolary abbreviations from the headers/closings of Cicero's letters
# (Perseus corpus: Att./Fam./QFr.). SAL. = salutem (460 att.), S.D. = salutem
# dicit, DESIG./DES. = designatus, PROPR. = pro praetore. Conventionally all-caps
# in the letter address lines.
_abbrev_exc_epistolary = "SAL. S.D. DESIG. DES. PROPR.".split()

# Magistracy / titulature abbreviations (cf. Wikipedia, "List of classical
# abbreviations", https://en.wikipedia.org/wiki/List_of_classical_abbreviations
# retrieved 2026-07-06): Pr. = praetor (also serving pridie in date formulae,
# a shorter alternate to the stock Prid.), Tr. = tribunus, Praef. = praefectus,
# Proc. = procurator, Cens. = censor, Aed. = aedilis, Pont. = pontifex,
# Eq. = eques, Vet. = veteranus, Sac. = sacerdos/sacrum, P.M. = pontifex maximus.
# The all-caps PRAET. (praetor), TR. (tribunus, "TR. PL.") and PR. (praetor,
# "PRO PR.") occur in Cicero letter address lines.
_abbrev_exc_magistracy = (
    "Pr. Tr. Praef. Proc. Cens. Aed. Pont. Eq. Vet. Sac. P.M. PRAET. TR. PR."
).split()

# Epigraphic funerary / dedicatory formulae, compact (no-space) forms (cf.
# Wikipedia, "List of classical abbreviations", retrieved 2026-07-06):
# D.M.(S.) = Dis Manibus (Sacrum), H.S.E. = hic situs est, S.T.T.L. = sit tibi
# terra levis, V.S.L.M. = votum solvit libens merito, B.M.(F.) = bene merenti
# (fecit), H.M.P. = hoc monumentum posuit, S.P.Q.R. Being multi-period, these
# also acquire case permutations and the v->u image (V.S.L.M. -> U.S.L.M.)
# through the variant pipeline below, as with the existing A.U.C./S.C. entries.
_abbrev_exc_epigraphic = (
    "D.M. D.M.S. H.S.E. S.T.T.L. V.S.L.M. B.M. B.M.F. H.M.P. S.P.Q.R."
).split()


# Combine all abbreviation lists
_abbrev_exc = (
    _abbrev_exc_praenomina
    + _abbrev_exc_calendar
    + _abbrev_exc_misc
    + _abbrev_exc_nomina
    + _abbrev_exc_tribus
    + _abbrev_exc_military
    + _abbrev_exc_epistolary
    + _abbrev_exc_magistracy
    + _abbrev_exc_epigraphic
)

# Build all abbreviation variants (v/u, uppercase for single-period, and capitalization permutations)
_abbrev_exc_variants = []
for item in _abbrev_exc:
    # Generate v/u variants
    for variant in (item, item.replace("v", "u").replace("V", "U")):
        # For multi-period abbreviations, use permutation helper (excludes all-lowercase)
        _abbrev_exc_variants.extend(_capitalize_permutations(variant))
        # For single-period abbreviations, add explicit uppercase variant
        if variant.count(".") == 1:
            _abbrev_exc_variants.append(variant.upper())

_abbrev_exc = _abbrev_exc_variants

# Hand-picked lowercase abbreviations. The pipeline above intentionally does not
# lowercase the abbreviation lists, since a lowercase key can swallow the period
# of a genuine sentence-final word; lowercase forms are therefore added only when
# attested and non-colliding.
#   f.  = filius/filia in filiation formulae ("M. f." = Marci filius), pervasive
#         in Roman nomenclature.
#   fl. = floruit (editorial/biographical usage; the capitalized Fl. = Flavius
#         lives in the nomina list above).
_abbrev_exc_lower = ["f.", "fl."]

# Update exceptions

for orth in set(_abbrev_exc) | set(_abbrev_exc_lower):
    _exc[orth] = [{ORTH: orth}]

TOKENIZER_EXCEPTIONS = update_exc(BASE_EXCEPTIONS, _exc)
