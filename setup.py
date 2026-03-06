#!/usr/bin/env python
from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

with open("requirements.txt", "r", encoding="utf-8") as fh:
    requirements = [line.strip() for line in fh if line.strip() and not line.startswith("#")]

setup(
    name="rip302-sdk",
    version="0.1.0",
    author="BetsyMalthus",
    author_email="not-provided@example.com",
    description="RustChain RIP-302 Agent Economy Python SDK",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/BetsyMalthus/rip302-sdk",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Developers",
        "Topic :: Software Development :: Libraries :: Python Modules",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
    ],
    python_requires=">=3.8",
    install_requires=requirements,
    keywords="rustchain, rip302, agent-economy, blockchain, api-client",
    project_urls={
        "Source": "https://github.com/BetsyMalthus/rip302-sdk",
        "Tracker": "https://github.com/BetsyMalthus/rip302-sdk/issues",
    },
)