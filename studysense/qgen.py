
# studysense/qgen.py
"""Simple NLP-style utilities for extracting key terms and generating cloze questions."""

from dataclasses import dataclass
from typing import List
from collections import Counter
import re


STOPWORDS = {
    "the", "a", "an", "and", "or", "in", "on", "of", "for", "to", "is", "are",
    "was", "were", "be", "been", "am", "as", "at", "by", "with", "that", "this",
    "it", "from", "we", "you", "they", "i", "our", "their", "your", "but", "so",
    "if", "then", "than", "can", "could", "should", "would", "do", "does", "did",
    "have", "has", "had"
}


@dataclass
class ClozeQuestion:
    sentence_with_blank: str
    answer: str


def split_into_sentences(text: str) -> List[str]:
    text = re.sub(r"\s+", " ", text.strip())
    parts = re.split(r"(?<=[\.\?\!])\s+", text)
    return [s.strip() for s in parts if len(s.strip()) > 20]


def _tokenise(text: str) -> List[str]:
    tokens = re.findall(r"[A-Za-z]+", text.lower())
    return tokens


def extract_key_terms(text: str, max_terms: int = 10) -> List[str]:
    tokens = _tokenise(text)
    content_tokens = [t for t in tokens if t not in STOPWORDS and len(t) > 3]
    counts = Counter(content_tokens)
    most_common = [word for word, _ in counts.most_common(max_terms)]
    return most_common


def generate_cloze_questions(text: str, max_questions: int = 10) -> List[ClozeQuestion]:
    sentences = split_into_sentences(text)
    if not sentences:
        return []

    key_terms = extract_key_terms(text, max_terms=max_questions * 2)
    questions: List[ClozeQuestion] = []
    used_sentences = set()

    for term in key_terms:
        pattern = re.compile(rf"\b{re.escape(term)}\b", re.IGNORECASE)
        for idx, sent in enumerate(sentences):
            if idx in used_sentences:
                continue
            if pattern.search(sent):
                sentence_with_blank = pattern.sub("_____", sent, count=1)
                questions.append(ClozeQuestion(sentence_with_blank=sentence_with_blank, answer=term))
                used_sentences.add(idx)
                break

        if len(questions) >= max_questions:
            break

    return questions
