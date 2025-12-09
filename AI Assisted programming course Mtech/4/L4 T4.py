"""
Zero-shot vs Few-shot vowel counting

This script contains two implementations:

1) count_vowels_zero(s): a concise zero-shot style function returning the total number of ASCII vowels (a,e,i,o,u) in a string.
2) count_vowels_few(s, include_y=False): a few-shot style, more robust function that normalizes Unicode (so accented vowels count), returns a per-vowel breakdown and a total, and optionally treats 'y' as a vowel.

The file also includes example tests and a small interactive prompt to compare outputs.
"""

from typing import Dict
import unicodedata


def count_vowels_zero(s: str) -> int:
	"""Zero-shot style: simple total vowel count (ASCII vowels only).

	Args:
		s: input string

	Returns:
		Total count of vowels (a,e,i,o,u) in the string (case-insensitive).
	"""
	if not isinstance(s, str):
		raise TypeError("Input must be a string")
	vowels = set("aeiou")
	return sum(1 for ch in s.lower() if ch in vowels)


def _strip_accents(s: str) -> str:
	"""Normalize unicode string and strip diacritics (accents).

	Example: 'résumé' -> 'resume'
	"""
	nkfd = unicodedata.normalize("NFKD", s)
	return "".join(ch for ch in nkfd if not unicodedata.combining(ch))


def count_vowels_few(s: str, include_y: bool = False) -> Dict[str, int]:
	"""Few-shot style: robust vowel counter with per-vowel breakdown.

	Args:
		s: input string
		include_y: if True, treat 'y' as a vowel

	Returns:
		dict: counts per vowel and a 'total' key
	"""
	if not isinstance(s, str):
		raise TypeError("Input must be a string")

	base_vowels = ['a', 'e', 'i', 'o', 'u']
	if include_y:
		base_vowels.append('y')

	cleaned = _strip_accents(s).lower()
	counts = {v: 0 for v in base_vowels}
	for ch in cleaned:
		if ch in counts:
			counts[ch] += 1
	counts['total'] = sum(counts[v] for v in base_vowels)
	return counts


def _print_comparison(text: str, include_y: bool = False) -> None:
	"""Print a side-by-side comparison for a single input text."""
	print("Input:", text)
	try:
		z = count_vowels_zero(text)
		f = count_vowels_few(text, include_y=include_y)
		print(f"Zero-shot total: {z}")
		print(f"Few-shot breakdown: {f}")
	except TypeError as e:
		print("Error:", e)
	print("-" * 60)


def _run_examples():
	examples = [
		("A man, a plan, a canal: Panama", False),
		("résumé", False),
		("résumé", True),
		("sky", True),
		("", False),
	]
	print("Example comparisons:\n")
	for txt, include_y in examples:
		_print_comparison(txt, include_y=include_y)


def main():
	# Show examples first
	_run_examples()

	# Interactive loop
	print("\nInteractive: enter text to compare outputs (type 'quit' to exit)")
	while True:
		s = input('\nEnter text: ')
		if s.strip().lower() == 'quit':
			break
		yn = input("Treat 'y' as vowel? (y/N): ").strip().lower()
		include_y = yn == 'y'
		_print_comparison(s, include_y=include_y)


if __name__ == '__main__':
	main()

