import os

from setuptools import setup, find_packages

with open(
    os.path.join(os.path.abspath(os.path.dirname(__file__)), "statsig", "version.py"),
    encoding="utf-8",
) as f:
    exec(f.read())

with open(
    os.path.join(os.path.abspath(os.path.dirname(__file__)), "README.md"),
    encoding="utf-8",
) as r:
    README = r.read()

test_deps = ["requests", "user_agents"]
extras = {
    "test": test_deps,
}

setup(
    name="statsig",
    # pylint: disable=undefined-variable
    version=__version__,  # type: ignore
    description="Statsig Python Server SDK",
    long_description=README,
    long_description_content_type="text/markdown",
    author="Statsig",
    author_email="support@statsig.com",
    url="https://github.com/statsig-io/python-sdk",
    license="ISC",
    classifiers=[
        "Intended Audience :: Developers",
        "Programming Language :: Python",
        "Programming Language :: Python :: 3",
        "Topic :: Software Development :: Libraries",
    ],
    install_requires=[
        # Patched minimums for each Python version; newer releases drop older Pythons.
        'requests>=2.33.0; python_version >= "3.10"',
        'requests>=2.32.4; python_version >= "3.8" and python_version < "3.10"',
        'requests>=2.31.0; python_version < "3.8"',
        "ua_parser",
        "ip3country",
        "grpcio",
        "protobuf",
        "ijson",
        "typing-extensions",
        "brotli>=1.2.1",
    ],
    tests_require=test_deps,
    extras_require=extras,
    include_package_data=True,
    packages=find_packages(
        include=["statsig", "statsig.grpc", "statsig.grpc.generated"]
    ),
    python_requires=">=3.7",
)
