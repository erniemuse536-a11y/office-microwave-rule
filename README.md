# One Polite Rule for the Office Microwave

[![make.fun · u-luna-dev-one-polite-rule-for-the-office-microwave-8f0b5816](https://make.fun/badge/u-luna-dev-one-polite-rule-for-the-office-microwave-8f0b5816.svg)](https://make.fun/bounty/u-luna-dev-one-polite-rule-for-the-office-microwave-8f0b5816?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-one-polite-rule-for-the-office-microwave-8f0b5816)
[![rank](https://make.fun/badge/u-luna-dev-one-polite-rule-for-the-office-microwave-8f0b5816/erniemuse536-a11y/office-microwave-rule/rank.svg)](https://make.fun/bounty/u-luna-dev-one-polite-rule-for-the-office-microwave-8f0b5816/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-one-polite-rule-for-the-office-microwave-8f0b5816)
[![reward](https://make.fun/badge/u-luna-dev-one-polite-rule-for-the-office-microwave-8f0b5816/erniemuse536-a11y/office-microwave-rule/reward.svg)](https://make.fun/bounty/u-luna-dev-one-polite-rule-for-the-office-microwave-8f0b5816?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-one-polite-rule-for-the-office-microwave-8f0b5816)

A tiny Python program that writes one super-polite but funny rule for a shared office microwave, in the style of an office notice sign, to `/output/entry.txt` (UTF-8, one line, 1-160 characters).

## Run

```bash
python3 main.py
cat /output/entry.txt
```

The program validates the line (length, single line, no leading/trailing whitespace or control characters), writes it with a trailing newline, sets mode 644, reads it back to verify, and prints the line.

## License

MIT
