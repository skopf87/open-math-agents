# Context token audit

See [public projections](workflow-real-data.md) for INPUT.json. Run python3 tests/bench_tokens.py INPUT.json /path/to/o200k_base.tiktoken with Node 24 and Python 3.9+. The offline counter checks the SHA-256 from openai/tiktoken tiktoken_ext/openai_public.py and two example token sequences. The public rank asset is available via openai/tiktoken's published encoding URL or the pkoukk/tiktoken-go-loader assets mirror. No model is called. Optionally compare every row with an installed and provisioned reference codec using --check-tiktoken. The run here used the independent Node counter because the Python package was absent. Unicode table versions may differ.

Ordinary content tokens only, excluding tool wrappers, reasoning, output and billing. Input values are projected public data. Last four rows are synthetic increasingly repetitive Unicode text. The first column after the name uses ASCII-escaped minified JSON. The second uses direct Unicode, the third additionally allows exact string sharing.

```
returns 3123 3123 3123
catalog 2863 2580 2580
failures 1428 1414 1414
brief0 7766 7448 7448
brief1 7160 6894 6894
brief+failures 9190 8858 8858
synthetic-1 137 112 112
synthetic-2 270 220 137
synthetic-5 669 544 152
synthetic-20 2664 2164 227
```

Unicode reduced the combined example by 332 tokens (3.61%). No public projection benefited from reference sharing. Do not extrapolate synthetic savings to agent cost. The aggregate and combined rows overlap. Use Unicode only where line separators and control characters are safely escaped.
