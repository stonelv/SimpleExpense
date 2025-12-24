from setuptools import setup, find_packages
import pathlib

# 读取README.md
HERE = pathlib.Path(__file__).parent
README = (HERE / "README.md").read_text(encoding='utf-8')

setup(
    name='SimpleExpense',
    version='1.0.0',
    description='简易记账器 - 基于Python 3.12+的命令行应用',
    long_description=README,
    long_description_content_type='text/markdown',
    url='https://github.com/yourusername/SimpleExpense',
    author='SimpleExpense Team',
    author_email='your.email@example.com',
    license='MIT',
    classifiers=[
        'License :: OSI Approved :: MIT License',
        'Programming Language :: Python :: 3',
        'Programming Language :: Python :: 3.12',
    ],
    packages=find_packages(),
    include_package_data=True,
    entry_points={
        'console_scripts': [
            'simple-expense=simple_expense.__main__:main',
        ],
    },
)
