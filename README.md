# AI Resume Analyzer 🚀

An AI-powered Resume Analyzer that extracts skills from PDF resumes and compares them with job descriptions to help candidates identify skill gaps and improve their resumes.

## 🌐 Live Demo

Try the application here:

[**Open AI Resume Analyzer**](https://ai-resume-analyzer-poojitha.streamlit.app)

## ✨ Features

- Upload resumes in PDF format.
- Extract text and skills from resumes using OCR.
- Compare resume skills with job description requirements.
- Calculate resume match percentage.
- Display matching skills and missing skills.
- Add additional skills manually.
- Generate suggestions to improve your resume.
- Download an analysis report as a PDF.

## 🛠️ Technologies Used

- Python
- Streamlit
- PyMuPDF
- Pytesseract (OCR)
- Pillow
- ReportLab

## 📂 Project Structure

```text
Ai-Resume-Analyzer/
│
├── analyzer.py
├── app.py
├── streamlit_app.py
├── report_generator.py
├── requirements.txt
├── packages.txt
├── README.md
└── .gitignore
```

## ⚙️ Run Locally

1. Clone the repository:

```bash
git clone https://github.com/keesalampoojitha06/Ai-Resume-Analyzer.git
```

2. Open the project folder:

```bash
cd Ai-Resume-Analyzer
```

3. Install the required packages:

```bash
py -m pip install -r requirements.txt
```

4. Install Tesseract OCR and make sure it is configured on your system.

5. Run the Streamlit application:

```bash
py -m streamlit run streamlit_app.py
```

## 🎯 Project Goal

The goal of this project is to help job seekers understand how well their resumes match job descriptions and identify the skills they need to improve.

## 👩‍💻 Developer

**K. Poojitha**

B.Tech Computer Science and Engineering (Artificial Intelligence) Student

[GitHub](https://github.com/keesalampoojitha06) | [LinkedIn](https://www.linkedin.com/in/poojitha-k-68aa45417/)
## 📸 Project Screenshots

### Home Page
![Home Page](home.png)

### Resume Upload
![Resume Upload](resume-upload.png)

### Analysis Results
![Analysis Results](analysis-result.png)

### Match Report
![Match Report](match-report.png)
