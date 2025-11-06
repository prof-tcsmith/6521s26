# Machine Learning Course (6521s26)

## Course Overview

This repository contains comprehensive teaching materials for an 11-week Machine Learning course designed to take students from foundational concepts through advanced techniques. The course emphasizes hands-on learning through Jupyter notebooks, practical assignments, and ethical discussions about AI/ML applications.

### Course Learning Path

Students progress through:
- **Fundamentals** (Weeks 1-3): Python, data preparation, ML concepts
- **Supervised Learning** (Weeks 4-8): Regression, classification, SVMs, decision trees
- **Advanced Techniques** (Weeks 9-10): Ensemble methods, neural networks
- **Unsupervised Learning** (Week 11): Clustering algorithms

## Repository Structure

```
6521s26/
├── README.md                          # This file
├── COURSE_ORGANIZATION.md             # Detailed week-by-week breakdown
├── PROJECT_SUMMARY.md                 # Documentation of standardization work
├── html_to_qmd_converter.py          # Utility for HTML to QMD conversion
├── week01-course-intro-ml-fundamentals/          # Course intro & ML fundamentals
├── week02-python-fundamentals/                   # Python fundamentals
├── week03-data-preparation/                      # Data preparation
├── week04-linear-regression/                     # Linear regression
├── week05-logistic-regression/                   # Logistic regression
├── week06-k-nearest-neighbors/                   # K-nearest neighbors
├── week07-support-vector-machines/               # Support vector machines
├── week08-decision-trees-hyperparameter-tuning/  # Decision trees & hyperparameter tuning
├── week09-ensemble-methods/                      # Ensemble methods
├── week10-neural-networks/                       # Neural networks
├── week11-clustering-unsupervised-learning/      # Clustering & unsupervised learning
└── week12-reserved/                              # Reserved for future content
```

### File Types by Purpose

| File Type | Purpose | Count |
|-----------|---------|-------|
| `.qmd` | Quarto markdown source files (presentations, assignments, discussions, study guides) | 40 |
| `.ipynb` | Jupyter notebooks for interactive coding demonstrations | 25 |
| `.html` | Rendered output from QMD files | 22 |
| `.csv` | Datasets for assignments and demonstrations | 9 |
| `.pptx` | PowerPoint presentations for lecture delivery | 5 |
| `.zip` | QTI quiz packages for LMS import | 11 |
| `.md` | Legacy markdown files (being phased out) | 3 |
| `.py` | Python utility scripts | 1 |

**Total Files:** 110+ organized teaching materials

## File Naming Conventions

All course materials follow a standardized naming convention for easy identification and sorting:

### Pattern: `weekNN-description-with-hyphens.extension`

**Rules:**
- Week number is always two digits with leading zero: `week01`, `week02`, ..., `week11`
- Description uses lowercase words separated by hyphens
- No spaces, underscores, or special characters
- File extension indicates content type

### Examples by Content Type

**Presentations:**
- `week01-course-introduction.qmd` / `.html`
- `week04-part-a-ml-fundamentals.qmd` / `.html`
- `week10-neural-networks-intro.qmd` / `.html`

**Assignments:**
- `week01-assignment-ml-foundations-python-setup.qmd` / `.html`
- `week04-assignment-real-estate-price-prediction.qmd` / `.html`
- `week06-assignment.qmd` / `.html`

**Discussions:**
- `week01-discussion-building-learning-community.qmd` / `.html`
- `week03-discussion-data-preparation-ethics.qmd` / `.html`
- `week08-discussion.qmd`

**Study Guides:**
- `week01-study-guide.qmd`
- `week05-study-guide.qmd`
- `week11-study-guide.qmd`

**Jupyter Notebooks:**
- `week02-numpy.ipynb`
- `week04-linear-regression.ipynb`
- `week08-part3-decision-trees.ipynb`

**Datasets:**
- `week04-house-prices.csv`
- `hotel_bookings.csv`
- `telecom_churn_data.csv`

**Quizzes:**
- `week01-quiz-qti.zip`
- `week04-quiz-qti.zip`

## Quick Start Guide for Instructors

### Prerequisites

1. **Install Quarto**: Download from [quarto.org](https://quarto.org)
2. **Install Python**: Version 3.8+ with Jupyter
3. **Required Python Packages:**
   ```bash
   pip install numpy pandas matplotlib seaborn scikit-learn tensorflow jupyter
   ```

### Preparing Weekly Materials

#### 1. Review Content
Navigate to the week's folder and review all materials:
```bash
cd week04-linear-regression
ls -la
```

#### 2. Render Quarto Files
Generate HTML from QMD source files:

**Single file:**
```bash
quarto render week04-assignment-real-estate-price-prediction.qmd
```

**All QMD files in a week:**
```bash
quarto render week04-linear-regression/
```

**Entire repository:**
```bash
quarto render
```

#### 3. Test Jupyter Notebooks
Open and run all cells to ensure notebooks execute without errors:
```bash
jupyter notebook week04-linear-regression.ipynb
```

#### 4. Upload to LMS
- **Presentations (HTML):** Link or upload to course content area
- **Assignments (HTML):** Create assignment with rubric
- **Discussions (HTML/QMD):** Copy prompt text to discussion forum
- **Study Guides (QMD):** Render to HTML and share with students
- **Quizzes (ZIP):** Import QTI package into quiz tool
- **Notebooks (IPYNB):** Share via GitHub, JupyterHub, or download link
- **Datasets (CSV):** Upload to Files section

### Modifying Course Materials

#### Editing QMD Files
1. Open `.qmd` file in text editor (VS Code, RStudio, or any editor)
2. Edit content using Quarto markdown syntax
3. Render to preview changes: `quarto render filename.qmd`
4. Deploy updated HTML file

#### Editing Jupyter Notebooks
1. Open in Jupyter Lab/Notebook or VS Code
2. Edit cells and test execution
3. Clear outputs before committing: `Cell > All Output > Clear`
4. Save and commit changes

#### Adding New Content
Follow the naming convention:
```bash
# New assignment for Week 7
week07-assignment-svm-classifier.qmd

# New demonstration notebook for Week 9
week09-random-forests.ipynb
```

## Rendering Quarto Files

### What is Quarto?

Quarto is a scientific and technical publishing system that converts markdown files (`.qmd`) into multiple output formats (HTML, PDF, Word, etc.). It supports code execution, mathematical notation, and professional formatting.

### Basic Rendering Commands

**Render single file:**
```bash
quarto render week01-study-guide.qmd
```

**Render to specific format:**
```bash
quarto render week01-study-guide.qmd --to html
quarto render week01-study-guide.qmd --to pdf
quarto render week01-study-guide.qmd --to docx
```

**Render all files in a directory:**
```bash
quarto render Week01/
```

**Preview with live reload:**
```bash
quarto preview week01-study-guide.qmd
```

### Common Rendering Issues

**Issue:** `quarto: command not found`
- **Solution:** Install Quarto from [quarto.org](https://quarto.org/docs/get-started/)

**Issue:** Python code blocks not executing
- **Solution:** Ensure Jupyter is installed: `pip install jupyter`

**Issue:** Missing Python packages
- **Solution:** Install required packages: `pip install numpy pandas matplotlib scikit-learn`

**Issue:** PDF rendering fails
- **Solution:** Install LaTeX: `quarto install tinytex`

## Weekly Content Summary

| Week | Topic | Presentations | Assignments | Discussions | Notebooks | Datasets | Quiz |
|------|-------|---------------|-------------|-------------|-----------|----------|------|
| 01 | Course Intro & ML Fundamentals | 2 | 1 | 1 | 0 | 0 | Yes |
| 02 | Python Fundamentals | 1 | 1 | 1 | 4 | 0 | Yes |
| 03 | Data Preparation | 1 | 1 | 1 | 3 | 0 | Yes |
| 04 | Linear Regression | 2 | 1 | 1 | 1 | 1 | Yes |
| 05 | Logistic Regression | 1 (PPT) | 1 | 1 | 4 | 0 | No |
| 06 | K-Nearest Neighbors | 1 (PPT) | 1 | 1 | 2 | 8 | No |
| 07 | Support Vector Machines | 0 | 1 | 1 | 2 | 0 | No |
| 08 | Decision Trees & Hyperparameter Tuning | 1 (PPT) | 1 | 1 | 4 | 0 | No |
| 09 | Ensemble Methods | 1 | 1 | 1 | 0 | 0 | No |
| 10 | Neural Networks | 2 | 0 | 1 | 4 | 0 | No |
| 11 | Clustering | 2 | 1 | 1 | 1 | 0 | No |
| 12 | Reserved | 0 | 0 | 0 | 0 | 0 | No |

**Totals:** 14 presentations, 11 assignments, 11 discussions, 25 notebooks, 9 datasets, 4 quizzes

## Key Features

### Study Guides
Every week includes a comprehensive study guide (7,000-8,500 words) containing:
- Learning objectives recap
- Key concepts and definitions
- Quick reference tables
- 10-12 practice questions with detailed answers
- Common pitfalls and tips
- Additional resources

### Discussion Prompts
All 11 weeks include standardized discussion prompts (340-850 lines) featuring:
- Real-world scenarios
- Ethical considerations
- Technical depth questions
- Peer interaction requirements
- Critical thinking components

### Assignments
Practical assignments emphasize:
- Real business contexts
- Complete data science workflows
- Code documentation requirements
- Interpretation of results
- Ethical considerations

### Jupyter Notebooks
Interactive demonstrations covering:
- Library fundamentals (NumPy, Pandas, Matplotlib)
- Algorithm implementations
- Real dataset applications
- Visualization techniques
- Best practices

## Support and Maintenance

### Version Control
This repository uses Git for version control. Key practices:
- Commit regularly with descriptive messages
- Keep QMD source files in version control
- HTML files can be regenerated from QMD
- Clear notebook outputs before committing

### Updates and Improvements
When updating materials:
1. Edit QMD source files (not HTML)
2. Test changes by rendering locally
3. Update COURSE_ORGANIZATION.md if structure changes
4. Maintain naming convention consistency
5. Update this README if major changes occur

### Getting Help
- **Quarto Documentation:** [quarto.org/docs](https://quarto.org/docs/)
- **Jupyter Documentation:** [jupyter.org/documentation](https://jupyter.org/documentation)
- **scikit-learn Documentation:** [scikit-learn.org](https://scikit-learn.org)

## Course Statistics

- **Duration:** 11 weeks (Week 12 reserved)
- **Total Teaching Materials:** 110+ files
- **Source Files (QMD):** 40 editable documents
- **Interactive Notebooks:** 25 Jupyter notebooks
- **Assessments:** 11 assignments, 11 discussions, 4 quizzes
- **Supporting Materials:** 9 datasets, 5 PowerPoint presentations
- **Documentation:** 11 comprehensive study guides

## Recent Improvements

This repository underwent a comprehensive 10-phase standardization project including:
- Fixed critical naming errors across all weeks
- Standardized all file names to consistent convention
- Created 21 QMD source files from HTML documents
- Developed 10 new comprehensive study guides
- Standardized and expanded all 11 discussion prompts
- Converted legacy markdown to QMD format

See [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md) for complete details on improvements made.

## License and Usage

These materials are designed for educational use in machine learning courses. Instructors should:
- Adapt content to match their teaching style
- Update datasets and examples as needed
- Add institution-specific policies and procedures
- Customize assessments for their student population

---

**Last Updated:** November 2025
**Course Code:** 6521s26
**Repository Maintainer:** Course Instructor
