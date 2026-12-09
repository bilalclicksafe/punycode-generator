# punycode-generator
Punycode Letter Generator

A simple Python utility by Clicksafe for finding Unicode characters that look similar to a character you enter.

The script uses the Unicode Consortium's confusables dataset and shows the matching characters along with their IDNA-encoded representations, where available.

Requirements

Python 3

requests

An internet connection to download the latest Unicode confusables dataset

Installation

pip install requests

Usage

python punycode-gen.py

Enter a single character when prompted, for example a. The script will list single-character Unicode lookalikes found in the dataset and their IDNA output.

If a character cannot be encoded, the script will show (could not encode).

Important Notes

This is a character lookup utility, not a vulnerability scanner. Its output does not prove that an application is vulnerable to account takeover or any other security issue.

Unicode confusables are based on visual similarity. They do not tell you whether a database collation, authentication system, or email provider treats two characters as equivalent.

Punycode and IDNA apply to domain names. The script encodes individual characters for reference, not complete email addresses or verified mailboxes.

Only perform security testing on systems you own or have permission to test.

For background on Unicode confusables, see Unicode Technical Standard #39.
