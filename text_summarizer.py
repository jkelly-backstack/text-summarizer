#!/usr/bin/env python3
"""
Text Summarizer - Extractive summarization using frequency analysis.
"""

import re
import argparse
from collections import Counter
from typing import List, Tuple


def split_into_sentences(text: str) -> List[str]:
    """Split text into sentences."""
    sentences = re.split(r'[.!?]+', text)
    return [s.strip() for s in sentences if s.strip()]


def split_into_words(text: str) -> List[str]:
    """Extract words from text."""
    words = re.findall(r'\b[a-zA-Z]+\b', text.lower())
    return [w for w in words if len(w) > 2]


def calculate_word_frequencies(text: str) -> Counter:
    """Calculate word frequencies, excluding stop words."""
    stop_words = {
        'the', 'a', 'an', 'and', 'or', 'but', 'is', 'are', 'was', 'were',
        'be', 'been', 'being', 'have', 'has', 'had', 'do', 'does', 'did',
        'will', 'would', 'could', 'should', 'may', 'might', 'must', 'shall',
        'can', 'need', 'dare', 'ought', 'used', 'to', 'of', 'in', 'for',
        'on', 'with', 'at', 'by', 'from', 'as', 'into', 'through', 'during',
        'before', 'after', 'above', 'below', 'between', 'under', 'again',
        'further', 'then', 'once', 'here', 'there', 'when', 'where', 'why',
        'how', 'all', 'each', 'few', 'more', 'most', 'other', 'some', 'such',
        'no', 'nor', 'not', 'only', 'own', 'same', 'so', 'than', 'too', 'very',
        'just', 'also', 'now', 'this', 'that', 'these', 'those', 'what', 'which'
    }
    
    words = split_into_words(text)
    return Counter(w for w in words if w not in stop_words)


def score_sentences(sentences: List[str], word_freq: Counter) -> List[Tuple[int, float]]:
    """Score each sentence by word frequency."""
    scores = []
    for i, sentence in enumerate(sentences):
        words = split_into_words(sentence)
        if not words:
            continue
        score = sum(word_freq.get(w, 0) for w in words) / len(words)
        scores.append((i, score))
    return scores


def extractive_summarize(text: str, ratio: float = 0.3) -> str:
    """Create extractive summary by selecting top sentences."""
    sentences = split_into_sentences(text)
    if len(sentences) <= 2:
        return text
    
    word_freq = calculate_word_frequencies(text)
    scores = score_sentences(sentences, word_freq)
    
    # Select top sentences by score
    num_sentences = max(1, int(len(sentences) * ratio))
    top_sentences = sorted(scores, key=lambda x: x[1], reverse=True)[:num_sentences]
    
    # Restore original order
    top_sentences.sort(key=lambda x: x[0])
    
    return ' '.join(sentences[i] for i, _ in top_sentences)


def main():
    parser = argparse.ArgumentParser(
        description="Extract key sentences to create summaries"
    )
    parser.add_argument('input', nargs='?', help='Input text file (or - for stdin)')
    parser.add_argument('-r', '--ratio', type=float, default=0.3, 
                        help='Summary ratio (0.1-1.0, default: 0.3)')
    parser.add_argument('-o', '--output', help='Output file')
    parser.add_argument('-j', '--json', action='store_true', help='JSON output')
    
    args = parser.parse_args()
    
    if args.input == '-':
        text = ''.join(__import__('sys').stdin.readlines())
    elif args.input:
        with open(args.input, 'r') as f:
            text = f.read()
    else:
        print("Error: Provide input file or use - for stdin")
        return
    
    summary = extractive_summarize(text, args.ratio)
    
    if args.json:
        print(json.dumps({'original_length': len(text), 'summary': summary}))
    elif args.output:
        with open(args.output, 'w') as f:
            f.write(summary)
        print(f"Summary saved to {args.output}")
    else:
        print(summary)


if __name__ == "__main__":
    import json
    main()
