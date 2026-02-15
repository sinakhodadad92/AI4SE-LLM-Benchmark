# AI4SE – LLM Benchmark for Code Refactoring & Test Generation

This repository evaluates Large Language Models on:

- Code refactoring
- Bug fixing
- Automated pytest test generation

## Metrics

- Test pass rate
- Regression detection
- Coverage %

## Usage

1. Set your API key:
   export OPENAI_API_KEY=your_key

2. Generate solution:
   python benchmark.py

3. Run evaluation:
   python test_runner.py