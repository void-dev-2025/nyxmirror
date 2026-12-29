from __future__ import annotations

import pytest

from nyxmirror.core import MirrorError, repo_name_from_url


@pytest.mark.parametrize(
    ("url", "expected"),
    [
        ("https://github.com/owner/repo.git", "repo"),
        ("https://github.com/owner/repo", "repo"),
        ("https://github.com/owner/repo/", "repo"),
        ("git@github.com:owner/repo.git", "repo"),
        ("git@github.com:owner/repo", "repo"),
        ("ssh://git@github.com/owner/repo.git", "repo"),
        ("https://gitlab.com/group/sub/repo.git", "repo"),
        ("file:///srv/git/my-repo.git", "my-repo"),
        ("repo.git", "repo"),
    ],
)
def test_repo_name_from_url(url: str, expected: str) -> None:
    assert repo_name_from_url(url) == expected


@pytest.mark.parametrize("url", ["", "   ", "https://github.com/owner/.git"])
def test_repo_name_from_url_rejects_bad_input(url: str) -> None:
    with pytest.raises(MirrorError):
        repo_name_from_url(url)
