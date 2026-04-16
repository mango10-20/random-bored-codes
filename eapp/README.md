# English Words Manager

A Python application with Tkinter UI for managing English words database.

## Features

- Input multiple English words (newline separated) with part of speech and Chinese meanings.
- Query all words in a scrollable list.
- Select multiple words and generate a PDF with words and meanings.

## Requirements

- Python 3.x
- reportlab (install via pip)

## Installation

1. Install dependencies: `pip install -r requirements.txt`
2. Run the application: `python main.py`

## Usage

1. In the "输入单词" tab, enter words in format: english pos chinese1 chinese2 (one per line).
2. Click "添加单词" to add to database.
3. In the "查询与生成PDF" tab, click "查询所有单词" to load words.
4. Select words and click "生成PDF" to generate PDF.