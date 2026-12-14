"""Keyword retrieval and out-of-scope guard for the course guide."""

import math
import re

from course_guide import GUIDE

STOPWORDS = set("a an and any are as at be been but by can could did do does for from had has have he her here him his how i if in is it its me my of on or our she so than that the their them then there these they this to us was we what when where which who why with would you your".split())

PHRASES = [
    (r"\b(more|extra|additional) time\b", " extension "),
    (r"\b(run|running|ran) out of time\b", " extension "),
]

SYNONYMS = {
    "deadline": ["access", "extension"],
    "stuck": ["help", "forum", "mentor"],
    "ask": ["forum", "mentor", "question"],
    "fail": ["pass", "attempt", "resubmit"],
    "retake": ["attempt", "resubmit"],
    "retry": ["attempt", "resubmit"],
    "grade": ["pass", "mark"],
    "score": ["pass", "mark"],
    "percent": ["pass", "mark"],
    "percentage": ["pass", "mark"],
    "test": ["quiz"],
    "exam": ["quiz", "final", "project"],
    "video": ["technical", "support", "help"],
    "bug": ["technical", "support", "help"],
    "broken": ["technical", "support", "help"],
    "error": ["technical", "support", "help"],
    "crash": ["technical", "support", "help"],
    "topic": ["module"],
    "subject": ["module"],
    "syllabus": ["module"],
    "curriculum": ["module"],
    "learn": ["module"],
    "duration": ["week", "finish", "hour"],
    "length": ["week", "finish", "hour"],
    "complete": ["finish"],
    "employer": ["verify", "link"],
    "proof": ["verify", "link"],
}

PREFIXES = [
    ("enrol", "enrol"),
    ("extend", "extens"),
    ("extens", "extens"),
    ("certif", "certif"),
    ("access", "access"),
    ("resubmi", "resubmit"),
    ("attempt", "attempt"),
    ("expir", "expire"),
]

MIN_SCORE = 1.3


def _stem(word):
    for prefix, canonical in PREFIXES:
        if word.startswith(prefix):
            return canonical
    if word.endswith("ss"):
        return word
    for suffix in ("ing", "ed", "s"):
        if word.endswith(suffix) and len(word) - len(suffix) >= 3:
            return word[: -len(suffix)]
    return word


def _tokens(text):
    text = text.lower().replace("’", "'")
    for pattern, replacement in PHRASES:
        text = re.sub(pattern, replacement, text)
    words = re.findall(r"[a-z0-9/]+", text)
    return [_stem(word) for word in words if word not in STOPWORDS]


def _expand(question):
    tokens = set(_tokens(question))
    for token in list(tokens):
        for synonym in SYNONYMS.get(token, []):
            tokens.add(_stem(synonym))
    return tokens


SECTION_TOKENS = {
    section_id: set(_tokens(section["title"] + " " + section["text"]))
    for section_id, section in GUIDE.items()
}


def _idf(token):
    document_frequency = sum(token in tokens for tokens in SECTION_TOKENS.values())
    return math.log(1 + len(GUIDE) / document_frequency) if document_frequency else 0.0


def section_scores(question):
    tokens = _expand(question)
    scores = {
        section_id: sum(_idf(token) for token in tokens if token in section_tokens)
        for section_id, section_tokens in SECTION_TOKENS.items()
    }
    return sorted(scores.items(), key=lambda item: item[1], reverse=True)


def best_sections(question, max_sections=2):
    ranked = section_scores(question)
    if not ranked or ranked[0][1] < MIN_SCORE:
        return []

    chosen = [ranked[0][0]]
    top_score = ranked[0][1]
    for section_id, score in ranked[1:max_sections]:
        if score >= 0.8 * top_score:
            chosen.append(section_id)
    return chosen


_ROLE = r"(mentors?|instructors?|teachers?|tutors?|lecturers?)"
OUT_OF_SCOPE = [
    ("general knowledge", r"\b(capital|country|geography|history|chemistry|physics|math problem)\b"),
    ("unsupported device question", r"\b(phone|mobile|tablet|ipad|android|ios|app)\b.*\b(course|access|do|use|download)\b|\b(course|access|do|use|download)\b.*\b(phone|mobile|tablet|ipad|android|ios|app)\b"),
    ("price or payment", r"\b(price|prices|pricing|cost|costs|fee|fees|pay|paying|payment|payments|paid|instal+ments?|discounts?|coupons?|free)\b"),
    ("refunds or cancellation", r"\b(refunds?|refunded|money back|reimburse\w*|cancel\w*)\b"),
    ("university credit", r"\b(credits?|ects|accredit\w*|degree|transcripts?|cpd|ceu)\b"),
    ("mentor names", r"\bnames?\b.*\b" + _ROLE + r"\b|\b" + _ROLE + r"\b.*\bnames?\b|\bwho\b.*\b(is|are|'s)\b.*\b" + _ROLE + r"\b|\bwho (teaches|runs|created|wrote)\b"),
]


def out_of_scope_topic(question):
    normalized = question.lower().replace("’", "'")
    for label, pattern in OUT_OF_SCOPE:
        if re.search(pattern, normalized):
            return label
    return None
