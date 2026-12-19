# Python PDF Toolkit

Merge, split and rotate PDF files from the command line.

## Features
- merge: join several PDFs into one
- split: extract pages such as 1-3,5 into a new PDF
- rotate: turn every page 90, 180 or 270 degrees clockwise
- Page ranges are validated against the real page count

## How to run
Needs Python 3.8+.

~~~
pip install -r requirements.txt
python pdftool.py merge a.pdf b.pdf -o merged.pdf
python pdftool.py split big.pdf --pages 1-3,5 -o extract.pdf
python pdftool.py rotate scan.pdf --degrees 90 -o rotated.pdf
~~~
