# One Polite Rule for the Office Microwave

A tiny Python program that writes one super-polite but funny rule for a shared office microwave, in the style of an office notice sign, to `/output/entry.txt` (UTF-8, one line, 1-160 characters).

## Run

```bash
python3 main.py
cat /output/entry.txt
```

The program validates the line (length, single line, no leading/trailing whitespace or control characters), writes it with a trailing newline, sets mode 644, reads it back to verify, and prints the line.

## License

MIT
