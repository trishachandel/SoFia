
# SoFia – Statement of Facts & Laytime Analyzer

SoFia (Statement of Facts Intelligent Analyzer) is a **Flask-based web application** designed to automate the parsing and calculation of **laytime** from shipping documents such as **Statement of Facts (SoF)** in PDF and DOCX formats.
It streamlines maritime logistics by extracting key data, computing laytime, and generating structured outputs.




## Features

- Upload **PDF/DOCX Statement of Facts** documents.
- Automatic parsing and data extraction .
- **Laytime calculation** and analysis.
- Export results in **CSV** and **JSON** formats.
- User-friendly **web interface** with real-time results.

## Tech
- **Backend**: Python, Flask
- **Frontend**: HTML (Jinja2 templates)
- **Data Handling**: Pandas
- **NLP & Time Parsing**: spaCy, regex, dateparser
- **Document Parsing**: pandas, python-docx, docx2txt, PyMuPDF
- **Outputs**: CSV, JSON


## Project Structure

```
SoFia/
│── app.py              # Flask entrypoint & routes
│── laytime.py          # Laytime calculation logic
│── parser.py           # Document parsing logic
│── requirements.txt    # Project dependencies
│
├── templates/          # HTML templates
│    ├── index.html
│    └── result.html
│
├── uploads/            # Uploaded SoF files (PDF/DOCX)
├── outputs/            # Generated CSV/JSON results
└── __pycache__/        # Bytecode cache
```
## Run Locally

1. Clone this repository:
   ```bash
   git clone https://github.com/trishachandel/SoFia.git
   cd SoFia
   ```

2. Create a virtual environment and install dependencies:
   ```bash
   python -m venv venv
   # Activate
   # Windows:
   venv\Scripts\activate
   # macOS/Linux:
   source venv/bin/activate

   pip install -r requirements.txt
   ```

3. Run the application:
   ```bash
   python app.py
   ```

4. Open your browser and go to:
   ```
   http://127.0.0.1:5000/
   ```

## Usage

1. Open the app in your browser and use the **Upload** form to select a Statement of Facts file (PDF/DOCX).
2. Click **Process**. The app parses events and computes **laytime**.
3. Results are rendered on the **result page** and saved into the `outputs/` folder as **CSV** and **JSON**.

**Sample files**: Check `uploads/` for example SoF documents.

**Generated outputs**: Processed results will appear in `outputs/` as `.csv` and `.json` for downstream analysis.



## Running Tests

After starting the server, upload one of the sample files from `uploads/`:
- `sample_sof.pdf`
- `Loading SOF_00001.docx`
- `Discharging SOF_00001.docx`

Confirm a new CSV/JSON pair appears in `outputs/` and the result page renders the parsed events and laytime totals.


## Configuration

- Default host: `127.0.0.1`
- Default port: `5000`
- Debug: `True`

You can change these in `app.py` by editing the `app.run(...)` parameters.
## Authors

- **Vishal Vijay Singh**
- **Ankush Malik**
- **Trisha Chandel**
- **Mauli Kukreti**

## License

This project is for educational and research purposes.
Commercial use requires permission from the contributors.
