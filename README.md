# Form Template Matcher

Recognizes which known form template a set of scanned pages belongs to. It reduces each page to its table lines, computes BRISK features with OpenCV, and compares them with saved templates using nearest-neighbor matching.

## Run it

The scripts use the `pdf2table` package from [Detect-Tables-In-PDFs](https://github.com/ashwani1310/Detect-Tables-In-PDFs), so clone both repositories side by side:

```bash
pip install -r requirements.txt
export PYTHONPATH=../Detect-Tables-In-PDFs
python template_insertion.py path/to/template_pages      # save a template
python image_template_matcher.py path/to/pages_to_check  # find the closest template
```

Each folder should contain `.jpg` page images. If nothing matches, the pages are saved as a new template. The match threshold is fixed in the code, so tune it for your forms.

Templates are saved in the current folder as Python pickles. Only load ones you created. This is an early project from 2017 and is not maintained.
