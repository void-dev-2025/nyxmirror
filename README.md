# NyxMirror

Sync and mirror Git repositories with one command.

NyxMirror is a small, no-nonsense CLI for keeping clean mirrors of the repositories you depend on. Point it at one or more Git remotes, and it will clone them as mirrors (or update existing mirrors) into a directory you control.

## Why

- Keep local or off-site mirrors of important repos.
- Sync forks/backups without hand-rolled scripts.
- One command, predictable layout, plain Git underneath.

## Install

```bash
# from source
git clone https://github.com/void-dev-2025/nyxmirror.git
cd nyxmirror
python -m pip install -e .
```

Requires Python 3.11+ and `git` on your PATH.

## Usage

Mirror one or more repositories:

```bash
nyxmirror sync https://github.com/owner/repo.git
nyxmirror sync git@github.com:owner/repo.git --into ./backups
```

Sync multiple repos at once:

```bash
nyxmirror sync \
  https://github.com/owner/one.git \
  https://github.com/owner/two.git \
  --into ./mirrors
```

Use a normal clone/fetch (instead of `git --mirror`):

```bash
nyxmirror sync https://github.com/owner/repo.git --no-mirror
```

Print the normalized name for a repo URL:

```bash
nyxmirror name https://github.com/owner/repo.git
# repo
```

## How it works

- For a new repo, NyxMirror runs `git clone --mirror <url> <dest>/<name>.git`.
- For an existing mirror, it runs `git remote update --prune` inside the mirror.
- With `--no-mirror`, it uses a normal clone and `git fetch --all --prune --tags`.

No magic. Just Git, with the boring parts handled for you.

## Development

```bash
python -m pip install -e .
python -m pytest
```

## License

MIT. See [LICENSE](LICENSE).
