from __future__ import annotations

from io import BytesIO
from pathlib import Path
from urllib.request import urlopen


def _readable(source: str | Path) -> Path | BytesIO:
    """
    Make a dataset source readable by polars.

    polars 2 fetches remote files with HTTP range requests, which
    raw.githubusercontent.com rejects, so remote files are downloaded first.

    Parameters
    ----------
    source : str or Path
        Local path or http(s) URL of the dataset.

    Returns
    -------
    Path or BytesIO
        The local path, or the downloaded file in memory.
    """
    if isinstance(source, str) and source.startswith(("http://", "https://")):
        with urlopen(source) as response:
            return BytesIO(response.read())
    return Path(source)
