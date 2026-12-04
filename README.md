# size-hawk

[![CI](https://github.com/Avapage/size-hawk/actions/workflows/ci.yml/badge.svg)](https://github.com/Avapage/size-hawk/actions/workflows/ci.yml)
[![Release](https://img.shields.io/github/v/release/Avapage/size-hawk)](https://github.com/Avapage/size-hawk/releases)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.10%2B-blue.svg)](pyproject.toml)
[![History](https://img.shields.io/badge/scans-git%20history-green)](https://github.com/Avapage/size-hawk)

**Find what is bloating your repository.** size-hawk lists the largest files in your working tree and the largest blobs in your entire git history, including big files you deleted long ago that still weigh down every clone.

## Use

```bash
size-hawk .               # top 10 in tree and history
size-hawk . --top 25 --json
```

Example:

```text
Largest files in the working tree:
     42.1 MB  assets/demo-video.mp4
Largest blobs in git history (deleted files still count):
    310.5 MB  backup/db-dump.sql
```

Deleting a big file does not shrink a repo; the blob lives in history
forever until it is rewritten. size-hawk tells you whether you have
that problem, and which files caused it, before your clones turn into
downloads nobody finishes.

## Install

```bash
pip install git+https://github.com/Avapage/size-hawk
```

Or download the wheel from the [latest release](https://github.com/Avapage/size-hawk/releases).

Standard library only. No network, no token, read-only.

## License

MIT
