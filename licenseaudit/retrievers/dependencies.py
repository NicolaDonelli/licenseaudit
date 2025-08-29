"""Requirements retrievers."""

from pathlib import Path
from typing import Literal, Optional, List

import tomli
from docutils.io import InputError
from requirements import parse as parse_requirements
from requirements.requirement import Requirement as ParsedRequirement

from licenseaudit.entities import Requirement
from licenseaudit.logging import WithLogging


class DependenciesRetriever(WithLogging):
    """Retrieve dependencies."""

    def __init__(
        self,
        source: Literal["txt", "lock"] = "lock",
        lockfile: Path = Path("pyproject.toml"),
    ) -> None:
        """
        Initialize the dependency retriever.

        :param source: source to retrieve dependencies from. It can be one of:
            * "txt": a txt file (e.g. requirements txt) acting as lockfile (i.e. the requirements must be closed and are supposed to be a complete set) compliant with PEP508 dependency specification format,
            * "lock": a lock file in toml format. E.g uv.lock, poetry.lock or pylock.toml as for PEP 751
        :param lockfile: path to the lockfile to use to retrieve dependencies.
        :param extras: optional list of extras to include in the checked dependencies.
            This option is used only with "pyproject-dependencies" or "pyproject-poetry" and must specify the names of
            the extras to include ad specified in the "project.optional-dependencies" or "tool.poetry.extras" sections.
            If not specified, all extras will be included.
        :raises FileNotFoundError: if `filepath` does not exist.
        """
        self.source = source
        self.lockfile = lockfile

        if not lockfile.exists():
            raise FileNotFoundError(lockfile)

    def _retrieve_from_txt(self) -> List[Requirement]:
        """
        Retrieve the list of dependencies from the txt file.

        :return: list of requirements.
        """

        def from_lockfile(reqs: List[ParsedRequirement]) -> bool:
            """
            Check whether reqs is a list of requirements coming from a proper lockfile.

            :param reqs: list of parsed requirements.:
            :return: whether reqs is from a proper lockfile.
            """
            return all(
                (len(r.specs) == 1 and r.specs[0][0] == "==")
                or (r.vcs is not None and r.revision is not None)
                for r in reqs
            )

        with open(self.lockfile.absolute(), "r") as f:
            reqs = list(parse_requirements(f.read()))

        if not from_lockfile(reqs):
            raise ValueError("The requirements file is not a proper lockfile. In particular, it must have only '==' or '@' dependency statements.")

        return [
            Requirement(
                name=r.name,
                version=r.specs[0][1] or r.revision,
                vcs=VCS(),
                source=r.vcs or "https://pypi.org/simple"
            )
            for r in reqs
        ]

    def _retrieve_from_lock(self) -> List[Requirement]:
        """
        Retrieve the list of dependencies from the section of the pylock.toml file.

        :return: list of requirements.
        """
        with open(self.lockfile.absolute(), "rb") as f:
            packages = tomli.load(f).get("packages", [])

        return [Requirement(name=p["name"], version=p["version"]) for p in packages]
