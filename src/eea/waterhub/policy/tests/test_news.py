"""External news validation tests."""

from types import SimpleNamespace

import pytest
from zope.interface import Invalid

from eea.waterhub.policy.news import IExternalNews, valid_external_url


@pytest.mark.parametrize(
    "url",
    ["https://example.org/article", "http://example.org/news?id=1"],
)
def test_valid_urls(url):
    assert valid_external_url(url)


@pytest.mark.parametrize(
    "url",
    ["", "/article", "javascript:alert(1)", "https://", "https://example.org/a b"],
)
def test_invalid_urls(url):
    assert not valid_external_url(url)


def test_internal_news_without_url():
    IExternalNews.validateInvariants(
        SimpleNamespace(external_news=False, external_url=None)
    )


def test_external_news_requires_url():
    with pytest.raises(Invalid, match="requires an external URL"):
        IExternalNews.validateInvariants(
            SimpleNamespace(external_news=True, external_url=None)
        )


def test_external_news_with_url():
    IExternalNews.validateInvariants(
        SimpleNamespace(external_news=True, external_url="https://example.org/news")
    )
