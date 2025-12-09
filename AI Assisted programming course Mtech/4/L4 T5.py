

from typing import Union
import os


def count_lines(file_path: str, ignore_blank: bool = False, encoding: str = 'utf-8') -> int:
	"""
	Count the number of lines in a text file.

	This function is defensive about the input path: it strips surrounding
	quotes and whitespace (useful when users paste a Windows path that
	includes surrounding double-quotes).
	"""

	# Normalize and defensively strip surrounding quotes/whitespace
	if not isinstance(file_path, str):
		raise TypeError("file_path must be a string path to a file")
	file_path = file_path.strip()
	# Remove surrounding single or double quotes if present
	if (file_path.startswith('"') and file_path.endswith('"')) or (
		file_path.startswith("'") and file_path.endswith("'")
	):
		file_path = file_path[1:-1].strip()

	# Expand user (~) and normalize path
	file_path = os.path.expanduser(file_path)

	try:
		with open(file_path, 'r', encoding=encoding, errors='replace') as f:
			if ignore_blank:
				# Count only non-empty lines (after stripping whitespace)
				return sum(1 for line in f if line.strip())
			else:
				# Count every line including blank ones
				return sum(1 for _ in f)

	except FileNotFoundError:
		# Re-raise with clearer message
		raise FileNotFoundError(f"File not found: {file_path}")
	except PermissionError:
		raise PermissionError(f"Permission denied when opening file: {file_path}")
	except OSError as e:
		# Generic I/O error
		raise OSError(f"Error reading file {file_path}: {e}")


def _interactive_demo():
	print("Count lines in a text file")
	path = input("Enter path to .txt file: ").strip()
	if not path:
		print("No path provided. Exiting.")
		return
	choice = input("Ignore blank lines? (y/N): ").strip().lower()
	ignore_blank = choice == 'y'
	try:
		n = count_lines(path, ignore_blank=ignore_blank)
		print(f"Lines counted: {n}")
	except Exception as e:
		print(f"Error: {e}")


if __name__ == '__main__':
	# Run a short interactive demo when executed directly
	_interactive_demo()

