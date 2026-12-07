# Detect Tables in PDFs

Image-processing code that finds the ruled lines of tables in scanned or rendered PDF pages, and uses them to recognize which known form a document belongs to. Built with OpenCV.

![A sample page next to its extracted table lines](docs/example.png)

## Extract table lines

Convert the PDF pages to images first (for example with `pdftoppm -jpeg file.pdf pages/page`), then:

```bash
pip install -r requirements.txt
python extract_skeleton.py pages/ output/
```

Each output image keeps the detected horizontal and vertical lines. Some fragments of text can remain, as in the example above.

## Match a form to a template

```bash
python template_insertion.py template_pages/      # save a template
python image_template_matcher.py pages_to_check/  # find the closest template
```

This reduces the pages to their table lines, computes BRISK features, and compares them with the saved templates using nearest-neighbor matching. Each folder should contain `.jpg` page images. If nothing matches, the pages are saved as a new template. The match threshold is fixed in the code, so tune it for your forms.

Templates are saved in the current folder as Python pickles. Only load ones you created.

## Code

Modules in `pdf2table/imageProcessing`:

- `detectLine.py`, `createSkeletonImage.py`: line detection and the skeleton image
- `coordinateGeometry.py`, `lineClustering.py`: geometry helpers and line grouping
- `adjustCoordinates.py`: conversion between PDF points and pixels
- `ocr.py`: text extraction with Tesseract, which must be installed separately
- `removeAmbiguity.py`, `textRepetitionModule.py`, `columnSpan.py`, `detectBlockLine.py`: experiments in mapping text to columns
- `cornerDetection.py`: an older experiment that needs OpenCV 2

Only the three scripts in the top folder are ready to run from the command line. This is an early project and is not maintained.
