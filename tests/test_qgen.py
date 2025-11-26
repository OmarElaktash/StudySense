
# tests/test_qgen.py
from studysense.qgen import split_into_sentences, extract_key_terms, generate_cloze_questions


def test_basic_pipeline():
    text = """Artificial intelligence is a branch of computer science.
    It focuses on building systems that can perform tasks that normally
    require human intelligence, such as perception, reasoning and learning."""

    sentences = split_into_sentences(text)
    assert len(sentences) >= 1

    terms = extract_key_terms(text, max_terms=5)
    assert len(terms) > 0

    questions = generate_cloze_questions(text, max_questions=3)
    assert 1 <= len(questions) <= 3
    for q in questions:
        assert "_____" in q.sentence_with_blank
        assert isinstance(q.answer, str) and q.answer
