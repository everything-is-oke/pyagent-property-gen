from setuptools import setup, find_packages

setup(
    name="pyagent-property-gen",
    version="1.0.0",
    description="Property-based test generator that infers function properties from docstrings and type hints to create Hypothesis test strategies",
    long_description=open("README.md").read(),
    long_description_content_type="text/markdown",
    author="PyAgent Team",
    author_email="pyagent@users.noreply.github.com",
    url="https://github.com/everything-is-oke/pyagent-property-gen",
    packages=find_packages(),
    python_requires=">=3.9",
    entry_points={
        "console_scripts": [
            "property-gen=property_gen.cli:main",
        ],
    },
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Topic :: Software Development :: Quality Assurance",
        "Topic :: Software Development :: Testing",
        "Topic :: Software Development :: Libraries :: Python Modules",
    ],
    keywords="ai agent property gen development tools",
)
