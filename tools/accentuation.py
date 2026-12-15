"""Words of polytonic Greek text that break the rules of accentuation and breathing.

A broken rule is evidence of a misread accent or breathing, or of a misprint, and either way a reason to
look at the page image. The rules are the standard ones: one accent to a word, none on a proclitic, two
on a word before an enclitic; an acute on any of the last three syllables, a circumflex on either of the
last two and only on a long vowel, a grave only on the last syllable and only before another word; a
breathing on every initial vowel, initial diphthong and initial rho, and elsewhere only on a doubled rho
or as the coronis of a crasis.
"""
import re
import unicodedata

ACUTE, GRAVE, CIRCUMFLEX = "́", "̀", "͂"
ACCENTS = {ACUTE, GRAVE, CIRCUMFLEX}
BREATHINGS = {"̓", "̔"}
DIAERESIS = "̈"
VOWELS = set("αεηιουω")
DIPHTHONGS = {"αι", "ει", "οι", "υι", "αυ", "ευ", "ου", "ηυ"}
APOSTROPHES = "'’ʼ᾽᾿"
STOPS = {".", ";", ":", "·", "·", ";"}  # a grave becomes acute before these, not before a comma
NUMERAL_SIGNS = {"ʹ", "΄", "ʹ"}
HYPHENS = {"-", "‐"}
GREEK_LETTERS = "Ͱ-Ͽἀ-῿"
COMBINING = "̀-ͯ"
TOKEN = re.compile(f"[{GREEK_LETTERS}{COMBINING}]+[{APOSTROPHES}]?|[^\\s\\w]")
GREEK = re.compile(f"[{GREEK_LETTERS}]")
LINE_BREAK_HYPHEN = re.compile(f"([{GREEK_LETTERS}][{COMBINING}]*)[-‐]\\s*(?=[{GREEK_LETTERS}])")
# Words written without an accent of their own, in letters only.
PROCLITICS = {"ο", "η", "οι", "αι", "εν", "εις", "ες", "εκ", "εξ", "ει", "ως", "ου", "ουκ", "ουχ"}
ENCLITICS = {
    "τις", "τι", "τινος", "του", "τινι", "τω", "τινα", "τινες", "τινων", "τισι", "τισιν", "τινας",
    "πως", "πη", "ποι", "ποθεν", "ποτε", "που", "πω", "γε", "τε", "τοι", "περ", "νυν", "θην", "νυ",
    "μου", "μοι", "με", "σου", "σοι", "σε", "ου", "οι", "ε", "σφισι", "σφισιν", "σφας", "σφων",
    "ειμι", "ει", "εστι", "εστιν", "εσμεν", "εστε", "εισι", "εισιν",
    "φημι", "φησι", "φησιν", "φαμεν", "φατε", "φασι", "φασιν",
}


def join_hyphens(text):
    """The text with Greek words hyphenated across line breaks joined. Migne hyphenates no Greek word
    except at a line break."""
    return LINE_BREAK_HYPHEN.sub(r"\1", text)


def letters(word):
    """The word in lower case without diacritics or apostrophe, with one form of sigma."""
    plain = "".join(c for c in unicodedata.normalize("NFD", word) if unicodedata.category(c) != "Mn")
    return plain.lower().strip(APOSTROPHES).replace("ς", "σ")


ENCLITIC_LETTERS = {word.replace("ς", "σ") for word in ENCLITICS}
PROCLITIC_LETTERS = {word.replace("ς", "σ") for word in PROCLITICS}


def syllables(word):
    """The word's letters as (base letter in lower case, set of its combining marks), and for each the
    number of its syllable, counting a diphthong as one; consonants before the first vowel count -1."""
    clusters = [(cluster[0].lower(), set(cluster[1:]))
                for cluster in re.findall(f".[{COMBINING}]*", unicodedata.normalize("NFD", word))]
    numbers, syllable, previous = [], -1, None
    for base, marks in clusters:
        if base in VOWELS:
            if not (previous and previous[0] + base in DIPHTHONGS and DIAERESIS not in marks
                    and not previous[1] & (ACCENTS | BREATHINGS)):
                syllable += 1
            previous = (base, marks)
        else:
            previous = None
        numbers.append(syllable)
    return clusters, numbers


def problems(text, page=True):
    """(offset, word, problem) for each word of text that breaks a rule. Text should be NFC, with words
    hyphenated across line breaks joined. On a page, its first word and a word before a hyphen may be
    parts of words broken across pages, and are passed over."""
    tokens = [(match.start(), match.group()) for match in TOKEN.finditer(text)]
    first_word = next((index for index, (offset, token) in enumerate(tokens) if GREEK.search(token)), None)
    found = []
    for index, (offset, token) in enumerate(tokens):
        following = tokens[index + 1][1] if index + 1 < len(tokens) else ""
        # Latin, headings in capitals and numerals are not judged.
        if (not GREEK.search(token) or token.isupper() or NUMERAL_SIGNS & set(token + following)
                or page and (index == first_word or following in HYPHENS)):
            continue
        word = token.rstrip(APOSTROPHES)
        elided = word != token
        plain = letters(word)
        if len(plain) < 2:
            continue
        before_word = bool(GREEK.search(following))
        before_enclitic = before_word and letters(following) in ENCLITIC_LETTERS
        clusters, numbers = syllables(word)
        # An enclitic written onto a word, as in οἷάπερ, takes no part in placing the word's own accent.
        last = numbers[-1] - (plain.endswith("περ") and len(plain) > 3)
        final = numbers[-1]
        accents = [(position, mark) for position, (base, marks) in enumerate(clusters) for mark in marks & ACCENTS]

        def report(problem):
            found.append((offset, word, problem))

        if not accents:
            if not elided and plain not in PROCLITIC_LETTERS and plain not in ENCLITIC_LETTERS:
                report("no accent")
        elif len(accents) > 1 and not before_enclitic and not plain.endswith("περ"):
            report("two accents")
        for position, mark in accents:
            after = last - numbers[position]
            if mark == GRAVE and after > 0:
                report("grave before the last syllable")
            elif mark == GRAVE and following in STOPS:
                report("grave before a stop")
            elif mark == CIRCUMFLEX and (after > 1 or clusters[position][0] in "εο"):
                report("circumflex on a short vowel or before the penult")
            elif mark == ACUTE and after > 2:
                report("acute before the antepenult")
            elif (mark == ACUTE and numbers[position] == final and before_word and not before_enclitic and not elided
                  and len(accents) == 1 and plain not in {"τισ", "τι"} and DIAERESIS not in clusters[position][1]):
                report("acute on the last syllable before another word")
            # Migne prints the grave before a comma too (decisions.md, 2026-12-14).
            elif (mark == ACUTE and numbers[position] == final and following == "," and not elided
                  and len(accents) == 1 and plain not in {"τισ", "τι"} and DIAERESIS not in clusters[position][1]):
                report("acute on the last syllable before a comma")
        # A breathing past the first syllable is wrong except on a doubled rho; on the first syllable
        # after a consonant it is the coronis of a crasis, as in κἂν.
        if any(marks & BREATHINGS and number > 0 and base != "ρ"
               for (base, marks), number in zip(clusters, numbers)):
            report("breathing inside the word")
        first_syllable = set().union(*(marks for (base, marks), number in zip(clusters, numbers) if number == 0))
        if clusters[0][0] in VOWELS and not first_syllable & BREATHINGS:
            report("no breathing")
        elif clusters[0][0] == "ρ" and not clusters[0][1] & BREATHINGS:
            report("no breathing on the initial rho")
    return found
