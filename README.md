# Text Summarizer

Extract key sentences to create summaries using frequency analysis.

## Features

- Extractive summarization (no ML required)
- Configurable summary ratio
- Handles large texts efficiently
- Zero dependencies

## Usage

### Basic summary (30% of original)
```bash
python text_summarizer.py article.txt
```

### Custom ratio (50% of original)
```bash
python text_summarizer.py article.txt -r 0.5
```

### From stdin
```bash
cat article.txt | python text_summarizer.py - -o summary.txt
```

### JSON output
```bash
python text_summarizer.py article.txt --json
```

## How It Works

1. Splits text into sentences
2. Calculates word frequencies (excluding stop words)
3. Scores each sentence by word frequency
4. Selects top sentences to meet target ratio
5. Returns sentences in original order

## Use Cases

- Article summarization
- Document compression
- Meeting notes
- Research paper abstracts

## Support

If this tool helps you, consider supporting development:
- GitHub Sponsors: @aidencole
- Ko-fi: ko-fi.com/aidencole
