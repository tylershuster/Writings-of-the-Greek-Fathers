"""The word index of the study view (cloudflare/study.js): every annotated word of every chapter under its
lemma, with the names and the glossary. tools/build_site.py writes it to site/words.json.

A known word carries no parse in the chapter files. Where the Morpheus parser is downloaded (README.md), the
index gives the parses it finds for each form in known-word-forms.tsv; they are the parser's, not the project's.
"""
import html
import itertools
import re
import unicodedata

import morphology
from build_chapter import read_table

SENTENCE = re.compile(r'<section class="sentence" id="([^"]+)".*?<p lang="grc">(.*?)</p>', re.S)
WORD = re.compile(r'<span class="word[^"]*"([^>]*)>([^<]*)</span>')
ATTRIBUTE = re.compile(r'data-([a-z]+)="([^"]*)"')

# Morpheus's lemma where it differs from the project's by more than a number or an accent.
PARSER_LEMMAS = {
    "γίνομαι": {"γίγνομαι"},
    "θέλω": {"ἐθέλω"},
    "λέγω": {"λέγω", "εἶπον"},
    "ὁράω": {"ὁράω", "εἶδον"},
    "εὐαγγελίζω": {"εὐαγγελίζομαι"},
}
PARSER_TERMS = {
    "pres": "present", "imperf": "imperfect", "fut": "future", "aor": "aorist", "perf": "perfect",
    "plup": "pluperfect", "futperf": "future-perfect",
    "act": "active", "mid": "middle", "pass": "passive", "mp": "middle-passive",
    "ind": "indicative", "subj": "subjunctive", "opt": "optative", "imperat": "imperative",
    "1st": "first-person", "2nd": "second-person", "3rd": "third-person",
    "nom": "nominative", "gen": "genitive", "dat": "dative", "acc": "accusative", "voc": "vocative",
    "masc": "masculine", "fem": "feminine", "neut": "neuter",
    "sg": "singular", "dual": "dual", "pl": "plural",
}


def bare(lemma):
    """The lemma's letters, without accents, capitals or the number Morpheus gives a homonym."""
    letters = unicodedata.normalize("NFD", lemma.rstrip("0123456789").lower())
    return "".join(letter for letter in letters if not unicodedata.combining(letter))


def tags(analysis):
    """Morpheus's analysis as parse tags of CONVENTIONS.md section 4, one for each form it may be. A declined
    word's tag has no word class, because Morpheus does not tell nouns, adjectives and pronouns apart."""
    features = analysis.features
    if "tense" not in features:
        prefix, order = [], ("case", "gender", "number")
    elif features.get("mood") == "inf":
        prefix, order = ["infinitive"], ("tense", "voice")
    elif "case" in features:
        prefix, order = ["participle"], ("tense", "voice", "case", "gender", "number")
    else:
        prefix, order = ["verb"], ("tense", "voice", "mood", "person", "number")
    if any(name not in features for name in order):
        return
    choices = [features[name].split("/") for name in order]
    for terms in itertools.product(*choices):
        yield "-".join(prefix + [PARSER_TERMS[term] for term in terms])


def parse_known_forms():
    """The possible parses of each form in known-word-forms.tsv that is inflected."""
    if not morphology.available():
        print("references/pymorpheus is not downloaded: known words are published without a parse")
        return {}
    parser = morphology.load_parser()
    parses = {}
    for form, lemma in read_table("known-word-forms.tsv").items():
        wanted = {bare(name) for name in PARSER_LEMMAS.get(lemma, {lemma})}
        analyses = parser.analyze(form) + parser.analyze(form[:1].upper() + form[1:])
        found = {tag for analysis in analyses if bare(analysis.lemma) in wanted for tag in tags(analysis)}
        # The vocative is listed only for a form that can be nothing else.
        found = {tag for tag in found if "vocative" not in tag} or found
        if found:
            parses[form] = sorted(found)
    return parses


def read_rows(path):
    with open(path, encoding="utf-8") as table:
        return [line.rstrip("\n").split("\t") for line in table][1:]


def build_word_index(chapter_paths):
    chapters, sentences, parses, lemmas = {}, [], {}, {}
    for path in chapter_paths:
        with open(path, encoding="utf-8") as chapter:
            chapter_text = chapter.read()
        for identifier, paragraph in SENTENCE.findall(chapter_text):
            chapters.setdefault(identifier.rsplit("-sentence-", 1)[0], path)
            greek, end = "", 0
            for word in WORD.finditer(paragraph):
                greek += paragraph[end:word.start()]
                end = word.end()
                annotation = {name: html.unescape(value) for name, value in ATTRIBUTE.findall(word.group(1))}
                if "parse" in annotation:
                    parse = parses.setdefault(annotation["parse"], len(parses))
                    lemmas.setdefault(annotation["lemma"], []).append(
                        [len(sentences), greek.count(" "), parse, annotation["gloss"]]
                    )
                greek += word.group(2)
            sentences.append([identifier, html.unescape(greek + paragraph[end:])])
    return {
        "chapters": chapters,
        "sentences": sentences,
        "parses": list(parses),
        # For each lemma, its places: sentence, word within the sentence counted by spaces, parse, gloss.
        "lemmas": lemmas,
        "names": {row[0]: {"english": row[1], "identification": row[3]} for row in read_rows("names.tsv")},
        "glossary": {
            row[0]: {"english": row[1], "alternatives": row[2], "reason": row[3]} for row in read_rows("glossary.tsv")
        },
        "known_lemmas": list(read_table("known-lemmas.tsv")),
        "known_forms": parse_known_forms(),
    }
