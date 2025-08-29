"""Entities module."""
from datetime import datetime
from typing import Optional, List, Tuple, Dict

from pydantic import BaseModel, field_validator, model_validator


class WithUrlAndPath(BaseModel):
    """Base model with url and path."""
    url: Optional[str] = None
    """The URL to the source tree."""
    path: Optional[str] = None
    """The path to the local directory of the source tree."""

    @model_validator(mode="after")
    def check_url_path(self):
        if self.path is None and self.url is None:
            raise ValueError("Either a url or a path must be specified.")


class WithSubdirectory(BaseModel):
    """Base model with subdirectory attribute."""
    subdirectory: Optional[str] = None
    """The subdirectory within the source tree where the project root of the project is (e.g. the location of the pyproject.toml file)."""


class VCS(WithUrlAndPath, WithSubdirectory):
    """Version control system model."""
    type: str
    """The type of version control system used."""
    requested_revision: Optional[str] = None
    """The branch/tag/ref/commit/revision/etc. that the user requested."""
    commit_id: str
    """The exact commit/revision number that is to be installed."""


class Directory(BaseModel, WithSubdirectory):
    """Record the local directory details for the source tree it contains."""

    path: Optional[str] = None
    """The path to the local directory of the source tree."""
    editable: Optional[bool] = False
    """A flag representing whether the source tree was an editable install at lock time."""
    subdirectory: Optional[str] = None
    """The subdirectory within the source tree where the project root of the project is (e.g. the location of the pyproject.toml file)."""


class CommonsArchiveSdist(WithUrlAndPath):
    """Model with attributes common to Archive and Sdist."""
    size: Optional[int] = None
    """The size of the archive file."""
    upload_time: Optional[datetime] = None
    """The time the file was uploaded."""
    hashes: Dict[str, str]
    """A dictionary listing known hash values of the file where the key is the hash algorithm and the value is the hash value."""


class Archive(CommonsArchiveSdist, WithSubdirectory):
    """A direct reference to an archive file to install from.
    (this can include wheels and sdists, as well as other archive formats containing a source tree)."""


class Sdist(CommonsArchiveSdist):
    """Details of a Source distribution file name for the package."""
    name: Optional[str] = None
    """The file name of the Source distribution file name file."""


class Requirement(BaseModel):
    """Requirement model."""

    name: str
    """The name of the requirement."""
    version: Optional[str]
    """The version of the requirement."""
    vcs: Optional[VCS] = None
    """Record the version control system details for the source tree it contains."""
    directory: Optional[Directory] = None
    """Record the local directory details for the source tree it contains."""
    archive: Optional[Archive] = None
    """A direct reference to an archive file to install from."""
    sdist: Optional[Sdist] = None
    """Details of a Source distribution file name for the package."""
    wheels: Optional[List[Sdist]] = None


class PackageInfo(BaseModel):
    """PackageInfo type."""

    name: str
    version: Optional[str] = None
    namever: str
    size: int = -1
    homePage: Optional[str] = None
    author: Optional[str] = None
    license: Optional[str] = None
    licenseCompat: bool = False
    errorCode: int = 0

    @field_validator("license", mode="after")
    @classmethod
    def validate_licence(cls, value: Optional[str]) -> Optional[str]:
        """
        Validate the licence.

        :param value: value to validate
        :return: validated value
        """
        if value is None:
            return value
        else:
            return value.upper()
