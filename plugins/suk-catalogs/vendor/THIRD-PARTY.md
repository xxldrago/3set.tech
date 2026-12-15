# Offline Russian word forms

`morphology.py` is an unchanged copy of the main SUK 1.5.49 matcher. Its exact
source path and SHA are in MORPHOLOGY-PROVENANCE.json. The Catalogs adapter uses
the same MorphologyEngine/check_term and its dictionary backend, not synonyms.

Bundled, unmodified pure-Python wheels (no system installation):

- pymorphy3 2.0.6, Danylo Halaiko and contributors, MIT.
  https://github.com/no-plagiarism/pymorphy3
  License and authors are in packages/pymorphy3-2.0.6.dist-info/licenses/.
- dawg2-python 0.9.0, MIT. License is in its dist-info directory.
- typing-extensions 4.16.0, Python Software Foundation license.
  License is in its dist-info/licenses/ directory.
- pymorphy3-dicts-ru 2.4.417150.4580142, Danylo Halaiko.
  https://github.com/no-plagiarism/pymorphy3-dicts
  The Python wrapper is MIT. Dictionary data is OpenCorpora revision 417150,
  compiled 2022-01-08, distributed under CC BY-SA 3.0:
  https://opencorpora.org/ and https://creativecommons.org/licenses/by-sa/3.0/
  Attribution and upstream license notice are retained in package METADATA and
  dictionary meta.json. Dictionary bytes are unmodified; their license does not
  change the license of the separate Catalogs application.

MORPHOLOGY-PROVENANCE.json records every wheel SHA256 and every bundled member
SHA256. Build rejects changed pinned files. No external dictionary download,
source discovery, model call or package install occurs during matching.
