from unittest import TestCase

from licenseaudit.entities import Requirement
from licenseaudit.retrievers.dependencies import DependenciesRetriever
from tests import RESOURCE_FOLDER


class TestDependenciesRetriever(TestCase):
    def test_retrieve_from_txt(self):
        retriever = DependenciesRetriever(
            source="txt",
            lockfile=RESOURCE_FOLDER / "requirements.txt",
        )
        to_check = [
            Requirement(name="certifi", specs=[("==", "2022.12.7")]),
            Requirement(name="cfg-load", specs=[("==", "0.9.0")]),
            Requirement(name="charset-normalizer", specs=[("==", "2.1.1")]),
            Requirement(name="deprecated", specs=[("==", "1.2.13")]),
            Requirement(name="idna", specs=[("==", "3.4")]),
            Requirement(name="mpu", specs=[("==", "0.23.1")]),
            Requirement(name="numpy", specs=[("==", "1.24.1")]),
            Requirement(name="pandas", specs=[("==", "1.5.2")]),
            Requirement(name="pydantic", specs=[("==", "1.10.4")]),
            Requirement(name="python-dateutil", specs=[("==", "2.8.2")]),
            Requirement(name="pytz", specs=[("==", "2022.7")]),
            Requirement(name="pytz-deprecation-shim", specs=[("==", "0.1.0.post0")]),
            Requirement(name="pyyaml", specs=[("==", "6.0")]),
            Requirement(name="requests", specs=[("==", "2.28.1")]),
            Requirement(name="scipy", specs=[("==", "1.9.3")]),
            Requirement(name="six", specs=[("==", "1.16.0")]),
            Requirement(name="tomli", specs=[("==", "2.0.1")]),
            Requirement(name="typing-extensions", specs=[("==", "4.4.0")]),
            Requirement(name="tzdata", specs=[("==", "2022.7")]),
            Requirement(name="tzlocal", specs=[("==", "4.2")]),
            Requirement(name="urllib3", specs=[("==", "1.26.13")]),
            Requirement(name="wrapt", specs=[("==", "1.14.1")]),
        ]
        self.assertEqual(retriever._retrieve_from_txt(), to_check)

    def test_retrieve_from_pyrpject_dependencies(self):
        retriever = DependenciesRetriever(
            source="pyproject-dependencies",
            filepath=RESOURCE_FOLDER / "pyproject_deps.toml",
            only_listed=True,
        )
