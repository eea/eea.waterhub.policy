"""External news behavior."""

from urllib.parse import urlsplit

from plone.autoform.interfaces import IFormFieldProvider
from plone.supermodel import model
from zope import schema
from zope.interface import Invalid, invariant, provider


def valid_external_url(value):
    """Accept absolute HTTP and HTTPS URLs."""
    try:
        url = urlsplit(value)
        return (
            url.scheme in ("http", "https")
            and bool(url.hostname)
            and not any(char.isspace() for char in value)
        )
    except ValueError:
        return False


@provider(IFormFieldProvider)
class IExternalNews(model.Schema):
    """Optional source URL for news hosted elsewhere."""

    external_news = schema.Bool(
        title="External news",
        default=False,
        required=False,
    )

    external_url = schema.URI(
        title="External URL",
        description="URL of the original news article.",
        required=False,
        constraint=valid_external_url,
    )

    @invariant
    def require_external_url(data):
        if data.external_news and not data.external_url:
            raise Invalid("External news requires an external URL.")
