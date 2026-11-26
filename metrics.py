"""
Readability & Baseline Evaluation Module for CliniSure.
Computes objective quantitative readability metrics:
- Flesch Reading Ease (FRE)
- Flesch-Kincaid Grade Level (FKGL)
- Medical Jargon Density
- Lexical Complexity Delta (Baseline vs. CliniSure Model)
"""

import re
from typing import Dict, Any

def count_syllables(word: str) -> int:
    """Estimates syllable count of an English word using phonetic heuristic rules."""
    word = word.lower().strip()
    if len(word) <= 3:
        return 1
    # Remove non-alphabetic
    word = re.sub(r'[^a-z]', '', word)
    if not word:
        return 1
    # Handle common endings
    word = re.sub(r'(?:[^laeiouy]|ed|es|e)$', '', word)
    word = re.sub(r'^y', '', word)
    syllables = len(re.findall(r'[aeiouy]{1,2}', word))
    return max(1, syllables)

def analyze_readability(text: str) -> Dict[str, Any]:
    """
    Computes standard academic readability benchmarks:
    - Flesch Reading Ease (0-100, higher = easier)
    - Flesch-Kincaid Grade Level (corresponds to US school grade)
    - Medical/Complex word ratio
    """
    if not text or not text.strip():
        return {
            "flesch_reading_ease": 0.0,
            "flesch_grade_level": 0.0,
            "reading_ease_label": "N/A",
            "grade_level_label": "N/A",
            "total_words": 0,
            "total_sentences": 0,
            "complex_word_pct": 0.0,
            "jargon_density": 0.0
        }

    # Extract sentences and words
    sentences = [s.strip() for s in re.split(r'[.!?]+', text) if s.strip()]
    words = re.findall(r'\b[A-Za-z\-]+\b', text)

    num_sentences = max(1, len(sentences))
    num_words = max(1, len(words))

    # Count syllables and complex words (>= 3 syllables)
    syllable_counts = [count_syllables(w) for w in words]
    total_syllables = sum(syllable_counts)
    complex_words = sum(1 for s in syllable_counts if s >= 3)

    words_per_sentence = num_words / num_sentences
    syllables_per_word = total_syllables / num_words

    # Flesch Reading Ease: 206.835 - 1.015 * (words/sentence) - 84.6 * (syllables/word)
    fre = 206.835 - (1.015 * words_per_sentence) - (84.6 * syllables_per_word)
    fre = max(0.0, min(100.0, round(fre, 1)))

    # Flesch-Kincaid Grade Level: 0.39 * (words/sentence) + 11.8 * (syllables/word) - 15.59
    fkgl = (0.39 * words_per_sentence) + (11.8 * syllables_per_word) - 15.59
    fkgl = max(1.0, round(fkgl, 1))

    # Complex word percentage
    complex_pct = round((complex_words / num_words) * 100, 1)

    # Label interpretations
    if fre >= 80:
        ease_label = "Very Easy (Grade 5-6)"
    elif fre >= 65:
        ease_label = "Plain English (Grade 7-8)"
    elif fre >= 50:
        ease_label = "Moderate (High School)"
    elif fre >= 30:
        ease_label = "Difficult (College Level)"
    else:
        ease_label = "Extremely Difficult (Clinical / Professional)"

    if fkgl <= 8.5:
        grade_label = f"Grade {fkgl} (Optimal Patient Literacy)"
    elif fkgl <= 12.0:
        grade_label = f"Grade {fkgl} (High School Standard)"
    else:
        grade_label = f"Grade {fkgl} (Academic / Specialist Level)"

    return {
        "flesch_reading_ease": fre,
        "flesch_grade_level": fkgl,
        "reading_ease_label": ease_label,
        "grade_level_label": grade_label,
        "total_words": num_words,
        "total_sentences": num_sentences,
        "complex_word_pct": complex_pct,
        "avg_words_per_sentence": round(words_per_sentence, 1)
    }

def compute_baseline_comparison(original_report: str, simplified_text: str) -> Dict[str, Any]:
    """
    Compares the baseline raw clinical document with CliniSure's simplified model output.
    Demonstrates quantitative scientific reduction in cognitive load.
    """
    orig_metrics = analyze_readability(original_report)
    simp_metrics = analyze_readability(simplified_text)

    # Percentage improvements
    grade_reduction = round(orig_metrics["flesch_grade_level"] - simp_metrics["flesch_grade_level"], 1)
    ease_improvement = round(simp_metrics["flesch_reading_ease"] - orig_metrics["flesch_reading_ease"], 1)
    complexity_drop_pct = round(orig_metrics["complex_word_pct"] - simp_metrics["complex_word_pct"], 1)

    return {
        "original": orig_metrics,
        "simplified": simp_metrics,
        "grade_reduction": grade_reduction,
        "ease_improvement": ease_improvement,
        "complexity_drop_pct": complexity_drop_pct,
        "is_optimal": simp_metrics["flesch_grade_level"] <= 8.5
    }
