# Detect Tables in PDFs

Image-processing code that finds the ruled lines of tables in scanned or rendered PDF pages. It uses OpenCV to separate table lines from text.

![A sample page next to its extracted table lines](docs/example.png)

## Run it

Convert the PDF pages to images first (for example with `pdftoppm -png file.pdf pages/page`), then:

```bash
pip install -r requirements.txt
python extract_skeleton.py pages/ output/
```

Each output image keeps the detected horizontal and vertical lines. Some fragments of text can remain, as in the example above.

## Code

Modules in `pdf2table/imageProcessing`:

- `detectLine.py`, `createSkeletonImage.py`: line detection and the skeleton image
- `coordinateGeometry.py`, `lineClustering.py`: geometry helpers and line grouping
- `adjustCoordinates.py`: conversion between PDF points and pixels
- `ocr.py`: text extraction with Tesseract, which must be installed separately
- `removeAmbiguity.py`, `textRepetitionModule.py`, `columnSpan.py`, `detectBlockLine.py`: experiments in mapping text to columns
- `cornerDetection.py`: an older experiment that needs OpenCV 2

Only the skeleton extraction is ready to run from the command line. This is an early project and is not maintained.
