from setuptools import setup, find_packages

setup(
    name="blackseagrain",
    version="1.0.0",
    description="Python client for BlackSeaGrain.io — real-time Ukraine grain & fertilizer prices API",
    long_description=open("README.md").read(),
    long_description_content_type="text/markdown",
    author="BlackSeaGrain.io",
    author_email="info@blackseagrain.io",
    url="https://github.com/theocartierstudio/blackseagrain-python",
    project_urls={
        "Homepage": "https://blackseagrain.io",
        "API Docs": "https://blackseagrain.io/api/docs",
        "Dataset (Kaggle)": "https://www.kaggle.com/datasets/blackseagrain/ukraine-black-sea-grain-prices-sepnov-2025",
        "Dataset (HuggingFace)": "https://huggingface.co/datasets/BlackSeaGrain/ukraine-black-sea-grain-prices",
    },
    packages=find_packages(),
    python_requires=">=3.7",
    install_requires=[],
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Intended Audience :: Financial and Insurance Industry",
        "Intended Audience :: Science/Research",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Topic :: Office/Business :: Financial",
        "Topic :: Scientific/Engineering :: Information Analysis",
    ],
    keywords="grain prices ukraine commodity api agriculture fertilizer black sea",
)
