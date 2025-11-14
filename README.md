# Resume Generator

A PyQt5-based desktop application for creating professional resumes in PDF format with a clean, modern layout.

## Features

### Core Functionality
- **User-friendly GUI**: Intuitive forms for entering resume information
- **Save/Load functionality**: Save resume data as JSON files for future editing
- **Professional PDF output**: Clean, well-formatted PDF generation
- **Menu system**: Full menu bar with keyboard shortcuts (Ctrl+S, Ctrl+O, Ctrl+N, etc.)

### PDF Layout Features
- **Document border**: Clean rectangular border around the entire page
- **Left-aligned header**: Name (24pt bold) and professional title (14pt blue)
- **Optimized contact layout**: Two-line contact information:
  - Line 1: Email • Phone • Location
  - Line 2: LinkedIn • Twitter • GitHub
- **Underlined section titles**: All major sections clearly marked:
  - Work Experience
  - Projects
  - Skills
  - Objective
  - Education (with year of study)
  - Personal Details (ID, passport, nationality, languages)
- **Two-column design**: 65% main content, 35% sidebar for optimal readability
- **Professional styling**: Consistent spacing, fonts, and colors
- **Skills alignment**: Two-column table layout for perfect skill presentation
- **Optimized margins**: 1.8cm top margin, 1cm sides for professional appearance

## Installation

1. **Create a virtual environment:**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

2. **Install dependencies:**
```bash
pip install -r requirements.txt
```

## Usage

### Running the Application
```bash
python main.py
```

### Working with Resume Data

**Creating a New Resume:**
1. Use `File > New` (Ctrl+N) to clear all fields
2. Fill in your resume information in the forms
3. Click "Generate PDF Resume" to create your PDF

**Saving Your Work:**
1. Fill in your resume information
2. Use `File > Save` (Ctrl+S) to save as JSON
3. Choose location and filename for your resume data

**Loading Existing Data:**
1. Use `File > Load` (Ctrl+O) to load a previously saved JSON file
2. All form fields will be populated with your saved data
3. Edit and update as needed

**Sample Data:**
- Load `sample_resume_data.json` to see example formatting
- Use the sample as a template for your own resume
- Sample includes all available fields with example values

## Available Form Fields

### Personal Information
- Full Name, Professional Title
- Email, Phone, Location
- LinkedIn, Twitter, GitHub profiles

### Professional Content
- **Objective**: Brief professional summary
- **Skills**: Technical and soft skills (multiple formats supported)
- **Work Experience**: Multiple positions with descriptions
- **Projects**: Personal and professional projects

### Academic & Personal Details
- **Education**: Degree, institution, dates, year of study, relevant courses
- **Personal Details**: ID number, passport, nationality, languages

All fields support save/load functionality and are professionally formatted in the PDF output.

## Project Structure

```
resume_gen/
├── main.py                    # PyQt5 GUI application
├── pdf_generator.py           # PDF generation with ReportLab
├── requirements.txt           # Python dependencies
├── sample_resume_data.json    # Example resume data
├── tests/                     # Test files
│   ├── test_layout.py         # Layout testing
│   ├── test_json.py           # JSON save/load testing
│   ├── test_new_fields.py     # New fields functionality testing
│   └── other test files...
└── venv/                      # Virtual environment
```

## Sample Resume Data Format

The application accepts resume data with the following structure:

### Personal Information
```json
{
  "personal": {
    "name": "JOHN DOE",
    "title": "Software Engineer",
    "email": "john@example.com",
    "phone": "+1 (555) 123-4567",
    "location": "San Francisco, CA",
    "linkedin": "linkedin.com/in/johndoe",
    "twitter": "@johndoe",
    "github": "github.com/johndoe"
  }
}
```

### Work Experience
```json
{
  "work_experience": [
    {
      "job_title": "Senior Software Engineer",
      "company_name": "Tech Corp",
      "start_date": "Jan 2020",
      "end_date": "Present",
      "location": "San Francisco, CA",
      "description": [
        "Led development of microservices architecture",
        "Mentored junior developers"
      ]
    }
  ]
}
```

### Skills
```json
{
  "skills": [
    "Python", "JavaScript", "React", "Node.js",
    "PostgreSQL", "Docker", "AWS", "Git"
  ]
}
```

### Education
```json
{
  "education": {
    "degree": "Bachelor of Science in Computer Science",
    "institution": "University of Technology",
    "start_date": "Sep 2018",
    "end_date": "May 2022",
    "year_of_study": "Graduated",
    "courses": ["Data Structures", "Algorithms", "Software Engineering"]
  }
}
```

### Personal Details
```json
{
  "personal_details": {
    "id_number": "1234567890123",
    "passport_number": "ABC123456",
    "nationality": "American",
    "languages": ["English", "Spanish", "French"]
  }
}
```

## Technical Details

### Dependencies
- **Python 3.7+**: Core runtime
- **PyQt5**: GUI framework for desktop interface
- **ReportLab**: PDF generation and layout engine
- **Pillow**: Image processing support

### PDF Generation
The application uses ReportLab to generate professional PDFs with:
- A4 page size with optimized margins
- Professional typography with Helvetica font family
- Two-column layout for optimal content organization
- Table-based skills alignment for clean presentation
- HTML-based text formatting for reliable underlines

### Layout Specifications
- **Page size**: A4 (210mm × 297mm)
- **Margins**: 1cm left/right, 1.8cm top, 1.5cm bottom
- **Column split**: 65% left content, 35% right sidebar
- **Font sizes**: 24pt name, 14pt title, 10pt body text
- **Colors**: Blue (#4472C4) for company names and title

## Development and Testing

### Running Tests
```bash
cd tests/
python test_layout.py      # Test PDF layout
python test_json.py        # Test save/load functionality
python test_new_fields.py  # Test new fields (education year, personal details)
```

### Layout Development History
The application went through several layout refinements:
1. **Initial implementation**: Basic two-column PDF generation
2. **Header improvements**: Left-aligned headers and reorganized contact info
3. **Section styling**: Added underlined section titles using HTML tags
4. **Skills optimization**: Implemented table-based alignment to prevent overflow
5. **Margin tuning**: Adjusted spacing for better visual hierarchy
6. **New fields addition**: Added year of study to education and personal details section

## New Features (v2.1)

### Education Enhancements
- **Year of Study**: Added field to specify current academic status
  - Examples: "1st Year", "Final Year", "Graduated", "Master's Student"
  - Appears in PDF below institution dates

### Personal Details Section
- **ID Number**: National identification number field
- **Passport Number**: Passport identification field  
- **Nationality**: Citizenship information
- **Languages**: Multiple language support (comma or newline separated)
- **PDF Location**: Appears in right column after education section

## Troubleshooting

### Common Issues
- **Skills overflow**: Ensure skills list isn't too long; use concise skill names
- **Missing fonts**: ReportLab uses system fonts; Helvetica is standard on most systems
- **JSON format**: Use the sample file as a template for proper data structure

### PDF Quality
- Generated PDFs are optimized for printing and digital sharing
- All text is selectable and searchable
- Layout is consistent across different operating systems

## Contributing

1. Fork the repository
2. Create tests for new features in the `tests/` directory
3. Follow the existing code structure and commenting style
4. Test your changes with sample data before submitting

## License

This project is open source and available for personal and professional use.

---

*Resume Generator v2.1 - Professional PDF resumes with comprehensive personal details.*