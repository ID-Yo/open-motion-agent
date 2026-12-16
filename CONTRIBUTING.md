# Contributing to Open Motion Agent

Start with [Getting started](docs/GETTING_STARTED.md). For a bug, include the smallest reproducible example and relevant tool versions. For a change, open a pull request from a focused branch or fork.

- Keep each new example independently runnable. Add a README with the scene, exact install and render commands, expected outputs, and asset provenance.
- Sample animation by absolute time. Verify repeatable seeks, including an out-of-order seek. Pin new dependencies and preserve their license notices.
- Run `python -m unittest discover -s tests -v` and the tests for any changed example. Run the relevant renderer, inspect stills and transitions, and fully decode the MP4.
- In the pull request, list the verification commands, observed results and known limitations. Include only source and assets you have permission to publish. Generated QA files and videos belong in ignored output directories.

Contributions to original project files are provided under the [MIT License](LICENSE).
