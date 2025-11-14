"""
Resume Generator - Main Application
A PyQt5-based GUI application for creating professional resumes in PDF format.
"""

import sys
import os
import json
from datetime import datetime
from PyQt5.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                            QHBoxLayout, QGridLayout, QLabel, QLineEdit, 
                            QTextEdit, QPushButton, QScrollArea, QFrame, 
                            QGroupBox, QFormLayout, QSpinBox, QMessageBox,
                            QFileDialog, QSplitter, QMenuBar, QAction)
from PyQt5.QtCore import Qt, pyqtSignal
from PyQt5.QtGui import QFont, QPalette, QColor, QKeySequence

from pdf_generator import ResumeGenerator

class WorkExperienceWidget(QWidget):
    """Widget for entering work experience information"""
    
    def __init__(self):
        super().__init__()
        self.init_ui()
    
    def init_ui(self):
        layout = QVBoxLayout()
        
        # Job Title
        self.job_title = QLineEdit()
        self.job_title.setPlaceholderText("e.g., Senior Software Engineer")
        
        # Company Name
        self.company_name = QLineEdit()
        self.company_name.setPlaceholderText("e.g., Tech Corp Inc.")
        
        # Date Range
        date_layout = QHBoxLayout()
        self.start_date = QLineEdit()
        self.start_date.setPlaceholderText("e.g., Jan 2020")
        self.end_date = QLineEdit()
        self.end_date.setPlaceholderText("e.g., Present")
        date_layout.addWidget(QLabel("From:"))
        date_layout.addWidget(self.start_date)
        date_layout.addWidget(QLabel("To:"))
        date_layout.addWidget(self.end_date)
        
        # Location
        self.location = QLineEdit()
        self.location.setPlaceholderText("e.g., San Francisco, CA")
        
        # Description
        self.description = QTextEdit()
        self.description.setPlaceholderText("Enter bullet points separated by newlines...")
        self.description.setMaximumHeight(100)
        
        # Add widgets to layout
        layout.addWidget(QLabel("Job Title:"))
        layout.addWidget(self.job_title)
        layout.addWidget(QLabel("Company:"))
        layout.addWidget(self.company_name)
        layout.addLayout(date_layout)
        layout.addWidget(QLabel("Location:"))
        layout.addWidget(self.location)
        layout.addWidget(QLabel("Description (one bullet per line):"))
        layout.addWidget(self.description)
        
        self.setLayout(layout)
    
    def set_data(self, data):
        """Populate the work experience widget with data"""
        if not data:
            return
        
        self.job_title.setText(data.get('job_title', ''))
        self.company_name.setText(data.get('company_name', ''))
        self.start_date.setText(data.get('start_date', ''))
        self.end_date.setText(data.get('end_date', ''))
        self.location.setText(data.get('location', ''))
        
        # Set description as newline-separated text
        description_text = '\n'.join(data.get('description', []))
        self.description.setPlainText(description_text)
    
    def get_data(self):
        """Return the work experience data as a dictionary"""
        return {
            'job_title': self.job_title.text().strip(),
            'company_name': self.company_name.text().strip(),
            'start_date': self.start_date.text().strip(),
            'end_date': self.end_date.text().strip(),
            'location': self.location.text().strip(),
            'description': [line.strip() for line in self.description.toPlainText().split('\n') if line.strip()]
        }
    
    def is_valid(self):
        """Check if the essential fields are filled"""
        return (self.job_title.text().strip() and 
                self.company_name.text().strip())

class ProjectWidget(QWidget):
    """Widget for entering project information"""
    
    def __init__(self):
        super().__init__()
        self.init_ui()
    
    def init_ui(self):
        layout = QVBoxLayout()
        
        # Project Name
        self.project_name = QLineEdit()
        self.project_name.setPlaceholderText("e.g., Carbon Monoxide CubeSat")
        
        # Affiliation
        self.affiliation = QLineEdit()
        self.affiliation.setPlaceholderText("e.g., University Lab")
        
        # Date Range
        date_layout = QHBoxLayout()
        self.start_date = QLineEdit()
        self.start_date.setPlaceholderText("e.g., Jan 2023")
        self.end_date = QLineEdit()
        self.end_date.setPlaceholderText("e.g., Dec 2023")
        date_layout.addWidget(QLabel("From:"))
        date_layout.addWidget(self.start_date)
        date_layout.addWidget(QLabel("To:"))
        date_layout.addWidget(self.end_date)
        
        # Location
        self.location = QLineEdit()
        self.location.setPlaceholderText("e.g., University Campus")
        
        # Description
        self.description = QTextEdit()
        self.description.setPlaceholderText("Enter project details, one bullet per line...")
        self.description.setMaximumHeight(100)
        
        # Add widgets to layout
        layout.addWidget(QLabel("Project Name:"))
        layout.addWidget(self.project_name)
        layout.addWidget(QLabel("Affiliation:"))
        layout.addWidget(self.affiliation)
        layout.addLayout(date_layout)
        layout.addWidget(QLabel("Location:"))
        layout.addWidget(self.location)
        layout.addWidget(QLabel("Description (one bullet per line):"))
        layout.addWidget(self.description)
        
        self.setLayout(layout)
    
    def set_data(self, data):
        """Populate the project widget with data"""
        if not data:
            return
        
        self.project_name.setText(data.get('project_name', ''))
        self.affiliation.setText(data.get('affiliation', ''))
        self.start_date.setText(data.get('start_date', ''))
        self.end_date.setText(data.get('end_date', ''))
        self.location.setText(data.get('location', ''))
        
        # Set description as newline-separated text
        description_text = '\n'.join(data.get('description', []))
        self.description.setPlainText(description_text)
    
    def get_data(self):
        """Return the project data as a dictionary"""
        return {
            'project_name': self.project_name.text().strip(),
            'affiliation': self.affiliation.text().strip(),
            'start_date': self.start_date.text().strip(),
            'end_date': self.end_date.text().strip(),
            'location': self.location.text().strip(),
            'description': [line.strip() for line in self.description.toPlainText().split('\n') if line.strip()]
        }
    
    def is_valid(self):
        """Check if the essential fields are filled"""
        return self.project_name.text().strip()

class PersonalDetailsWidget(QWidget):
    """Widget for entering personal identification details"""
    
    def __init__(self):
        super().__init__()
        self.init_ui()
    
    def init_ui(self):
        layout = QVBoxLayout()
        
        # ID Number
        self.id_number = QLineEdit()
        self.id_number.setPlaceholderText("e.g., 1234567890123")
        
        # Passport Number
        self.passport_number = QLineEdit()
        self.passport_number.setPlaceholderText("e.g., ABC123456")
        
        # Nationality
        self.nationality = QLineEdit()
        self.nationality.setPlaceholderText("e.g., South African, American, British")
        
        # Languages
        self.languages = QTextEdit()
        self.languages.setPlaceholderText("Enter languages you speak, one per line or separated by commas...")
        self.languages.setMaximumHeight(80)
        
        # Add widgets to layout
        layout.addWidget(QLabel("ID Number:"))
        layout.addWidget(self.id_number)
        layout.addWidget(QLabel("Passport Number:"))
        layout.addWidget(self.passport_number)
        layout.addWidget(QLabel("Nationality:"))
        layout.addWidget(self.nationality)
        layout.addWidget(QLabel("Languages:"))
        layout.addWidget(self.languages)
        
        self.setLayout(layout)
    
    def set_data(self, data):
        """Populate the personal details widget with data"""
        if not data:
            return
        
        self.id_number.setText(data.get('id_number', ''))
        self.passport_number.setText(data.get('passport_number', ''))
        self.nationality.setText(data.get('nationality', ''))
        
        # Set languages as newline-separated text
        languages_text = '\n'.join(data.get('languages', []))
        self.languages.setPlainText(languages_text)
    
    def get_data(self):
        """Return the personal details data as a dictionary"""
        # Parse languages from text (support both comma-separated and newline-separated)
        languages_text = self.languages.toPlainText().strip()
        if ',' in languages_text and '\n' not in languages_text:
            # Comma-separated
            languages = [lang.strip() for lang in languages_text.split(',') if lang.strip()]
        else:
            # Newline-separated
            languages = [lang.strip() for lang in languages_text.split('\n') if lang.strip()]
        
        return {
            'id_number': self.id_number.text().strip(),
            'passport_number': self.passport_number.text().strip(),
            'nationality': self.nationality.text().strip(),
            'languages': languages
        }

class EducationWidget(QWidget):
    """Widget for entering education information"""
    
    def __init__(self):
        super().__init__()
        self.init_ui()
    
    def init_ui(self):
        layout = QVBoxLayout()
        
        # Degree Name
        self.degree = QLineEdit()
        self.degree.setPlaceholderText("e.g., Bachelor of Science in Electrical Engineering")
        
        # Institution
        self.institution = QLineEdit()
        self.institution.setPlaceholderText("e.g., University of Technology")
        
        # Date Range
        date_layout = QHBoxLayout()
        self.start_date = QLineEdit()
        self.start_date.setPlaceholderText("e.g., Sep 2020")
        self.end_date = QLineEdit()
        self.end_date.setPlaceholderText("e.g., Current")
        date_layout.addWidget(QLabel("From:"))
        date_layout.addWidget(self.start_date)
        date_layout.addWidget(QLabel("To:"))
        date_layout.addWidget(self.end_date)
        
        # Year of Study
        self.year_of_study = QLineEdit()
        self.year_of_study.setPlaceholderText("e.g., 3rd Year, Final Year, Graduated")
        
        # Relevant Courses
        self.courses = QTextEdit()
        self.courses.setPlaceholderText("Enter relevant courses, one per line...")
        self.courses.setMaximumHeight(80)
        
        # Add widgets to layout
        layout.addWidget(QLabel("Degree:"))
        layout.addWidget(self.degree)
        layout.addWidget(QLabel("Institution:"))
        layout.addWidget(self.institution)
        layout.addLayout(date_layout)
        layout.addWidget(QLabel("Year of Study:"))
        layout.addWidget(self.year_of_study)
        layout.addWidget(QLabel("Relevant Courses (one per line):"))
        layout.addWidget(self.courses)
        
        self.setLayout(layout)
    
    def set_data(self, data):
        """Populate the education widget with data"""
        if not data:
            return
        
        self.degree.setText(data.get('degree', ''))
        self.institution.setText(data.get('institution', ''))
        self.start_date.setText(data.get('start_date', ''))
        self.end_date.setText(data.get('end_date', ''))
        self.year_of_study.setText(data.get('year_of_study', ''))
        
        # Set courses as newline-separated text
        courses_text = '\n'.join(data.get('courses', []))
        self.courses.setPlainText(courses_text)
    
    def get_data(self):
        """Return the education data as a dictionary"""
        return {
            'degree': self.degree.text().strip(),
            'institution': self.institution.text().strip(),
            'start_date': self.start_date.text().strip(),
            'end_date': self.end_date.text().strip(),
            'year_of_study': self.year_of_study.text().strip(),
            'courses': [line.strip() for line in self.courses.toPlainText().split('\n') if line.strip()]
        }
    
    def is_valid(self):
        """Check if the essential fields are filled"""
        return (self.degree.text().strip() and 
                self.institution.text().strip())

class ResumeGeneratorApp(QMainWindow):
    """Main application window"""
    
    def __init__(self):
        super().__init__()
        self.work_experience_widgets = []
        self.project_widgets = []
        self.init_ui()
    
    def init_ui(self):
        self.setWindowTitle("Resume Generator")
        self.setGeometry(100, 100, 900, 800)
        
        # Create menu bar
        self.create_menu_bar()
        
        # Create central widget with scroll area
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # Create scroll area
        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)
        scroll_area.setVerticalScrollBarPolicy(Qt.ScrollBarAsNeeded)
        scroll_area.setHorizontalScrollBarPolicy(Qt.ScrollBarAsNeeded)
        
        # Create main content widget
        content_widget = QWidget()
        main_layout = QVBoxLayout()
        
        # Personal Information Section
        personal_group = QGroupBox("Personal Information")
        personal_layout = QFormLayout()
        
        self.name = QLineEdit()
        self.name.setPlaceholderText("DINO J ALMIRALL")
        
        self.title = QLineEdit()
        self.title.setPlaceholderText("SPACE Engineering")
        
        self.email = QLineEdit()
        self.email.setPlaceholderText("dino@example.com")
        
        self.phone = QLineEdit()
        self.phone.setPlaceholderText("+1 (555) 123-4567")
        
        self.location = QLineEdit()
        self.location.setPlaceholderText("San Francisco, CA")
        
        self.linkedin = QLineEdit()
        self.linkedin.setPlaceholderText("linkedin.com/in/dino")
        
        self.twitter = QLineEdit()
        self.twitter.setPlaceholderText("@dino_twitter")
        
        self.github = QLineEdit()
        self.github.setPlaceholderText("github.com/dino")
        
        personal_layout.addRow("Full Name:", self.name)
        personal_layout.addRow("Professional Title:", self.title)
        personal_layout.addRow("Email:", self.email)
        personal_layout.addRow("Phone:", self.phone)
        personal_layout.addRow("Location:", self.location)
        personal_layout.addRow("LinkedIn:", self.linkedin)
        personal_layout.addRow("Twitter:", self.twitter)
        personal_layout.addRow("GitHub:", self.github)
        
        personal_group.setLayout(personal_layout)
        
        # Objective Section
        objective_group = QGroupBox("Objective")
        objective_layout = QVBoxLayout()
        
        self.objective = QTextEdit()
        self.objective.setPlaceholderText("Write your professional objective here...")
        self.objective.setMaximumHeight(100)
        
        objective_layout.addWidget(self.objective)
        objective_group.setLayout(objective_layout)
        
        # Skills Section
        skills_group = QGroupBox("Skills")
        skills_layout = QVBoxLayout()
        
        self.skills = QTextEdit()
        self.skills.setPlaceholderText("Enter your skills separated by commas or one per line...")
        self.skills.setMaximumHeight(100)
        
        skills_layout.addWidget(self.skills)
        skills_group.setLayout(skills_layout)
        
        # Work Experience Section
        work_exp_group = QGroupBox("Work Experience")
        work_exp_layout = QVBoxLayout()
        
        # Container for work experience widgets
        self.work_exp_container = QVBoxLayout()
        
        # Add first work experience widget
        self.add_work_experience()
        
        # Button to add more work experiences
        add_work_btn = QPushButton("Add Another Work Experience")
        add_work_btn.clicked.connect(self.add_work_experience)
        
        work_exp_layout.addLayout(self.work_exp_container)
        work_exp_layout.addWidget(add_work_btn)
        work_exp_group.setLayout(work_exp_layout)
        
        # Projects Section
        projects_group = QGroupBox("Projects")
        projects_layout = QVBoxLayout()
        
        # Container for project widgets
        self.projects_container = QVBoxLayout()
        
        # Add first project widget
        self.add_project()
        
        # Button to add more projects
        add_project_btn = QPushButton("Add Another Project")
        add_project_btn.clicked.connect(self.add_project)
        
        projects_layout.addLayout(self.projects_container)
        projects_layout.addWidget(add_project_btn)
        projects_group.setLayout(projects_layout)
        
        # Education Section
        education_group = QGroupBox("Education")
        education_layout = QVBoxLayout()
        
        self.education = EducationWidget()
        education_layout.addWidget(self.education)
        education_group.setLayout(education_layout)
        
        # Personal Details Section
        personal_details_group = QGroupBox("Personal Details")
        personal_details_layout = QVBoxLayout()
        
        self.personal_details = PersonalDetailsWidget()
        personal_details_layout.addWidget(self.personal_details)
        personal_details_group.setLayout(personal_details_layout)
        
        # Generate PDF Button
        generate_btn = QPushButton("Generate PDF Resume")
        generate_btn.clicked.connect(self.generate_pdf)
        generate_btn.setStyleSheet("""
            QPushButton {
                background-color: #1a4dc4;
                color: white;
                border: none;
                padding: 10px;
                font-size: 14px;
                font-weight: bold;
                border-radius: 5px;
            }
            QPushButton:hover {
                background-color: #1540a8;
            }
            QPushButton:pressed {
                background-color: #123691;
            }
        """)
        
        # Add all sections to main layout
        main_layout.addWidget(personal_group)
        main_layout.addWidget(objective_group)
        main_layout.addWidget(skills_group)
        main_layout.addWidget(work_exp_group)
        main_layout.addWidget(projects_group)
        main_layout.addWidget(education_group)
        main_layout.addWidget(personal_details_group)
        main_layout.addWidget(generate_btn)
        
        content_widget.setLayout(main_layout)
        scroll_area.setWidget(content_widget)
        
        # Set scroll area as central widget
        layout = QVBoxLayout()
        layout.addWidget(scroll_area)
        central_widget.setLayout(layout)
    
    def create_menu_bar(self):
        """Create the application menu bar"""
        menubar = self.menuBar()
        
        # File menu
        file_menu = menubar.addMenu('&File')
        
        # New action
        new_action = QAction('&New', self)
        new_action.setShortcut(QKeySequence.New)
        new_action.setStatusTip('Create a new resume')
        new_action.triggered.connect(self.new_resume)
        file_menu.addAction(new_action)
        
        file_menu.addSeparator()
        
        # Save action
        save_action = QAction('&Save', self)
        save_action.setShortcut(QKeySequence.Save)
        save_action.setStatusTip('Save resume data')
        save_action.triggered.connect(self.save_resume)
        file_menu.addAction(save_action)
        
        # Load action
        load_action = QAction('&Load', self)
        load_action.setShortcut(QKeySequence.Open)
        load_action.setStatusTip('Load resume data')
        load_action.triggered.connect(self.load_resume)
        file_menu.addAction(load_action)
        
        file_menu.addSeparator()
        
        # Exit action
        exit_action = QAction('E&xit', self)
        exit_action.setShortcut(QKeySequence.Quit)
        exit_action.setStatusTip('Exit application')
        exit_action.triggered.connect(self.close)
        file_menu.addAction(exit_action)
    
    def new_resume(self):
        """Clear all form fields for a new resume"""
        reply = QMessageBox.question(
            self, 
            'New Resume', 
            'Are you sure you want to clear all fields and start a new resume?',
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No
        )
        
        if reply == QMessageBox.Yes:
            self.clear_form()
    
    def save_resume(self):
        """Save resume data to a JSON file"""
        try:
            # Get save location from user
            filename, _ = QFileDialog.getSaveFileName(
                self, 
                "Save Resume Data", 
                f"Resume_Data_{datetime.now().strftime('%Y%m%d')}.json",
                "JSON Files (*.json);;All Files (*)"
            )
            
            if not filename:
                return  # User cancelled
            
            # Collect form data
            resume_data = self.collect_data()
            
            # Save to JSON file
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump(resume_data, f, indent=2, ensure_ascii=False)
            
            QMessageBox.information(
                self, 
                "Success", 
                f"Resume data saved successfully!\nSaved to: {filename}"
            )
            
        except Exception as e:
            QMessageBox.critical(
                self, 
                "Error", 
                f"An error occurred while saving the file:\n{str(e)}"
            )
    
    def load_resume(self):
        """Load resume data from a JSON file"""
        try:
            # Get file from user
            filename, _ = QFileDialog.getOpenFileName(
                self, 
                "Load Resume Data", 
                "",
                "JSON Files (*.json);;All Files (*)"
            )
            
            if not filename:
                return  # User cancelled
            
            # Load from JSON file
            with open(filename, 'r', encoding='utf-8') as f:
                resume_data = json.load(f)
            
            # Populate form with loaded data
            self.populate_form(resume_data)
            
            QMessageBox.information(
                self, 
                "Success", 
                f"Resume data loaded successfully!\nLoaded from: {filename}"
            )
            
        except Exception as e:
            QMessageBox.critical(
                self, 
                "Error", 
                f"An error occurred while loading the file:\n{str(e)}"
            )
    
    def clear_form(self):
        """Clear all form fields"""
        # Clear personal information
        self.name.clear()
        self.title.clear()
        self.email.clear()
        self.phone.clear()
        self.location.clear()
        self.linkedin.clear()
        self.twitter.clear()
        self.github.clear()
        
        # Clear objective and skills
        self.objective.clear()
        self.skills.clear()
        
        # Clear education
        self.education.degree.clear()
        self.education.institution.clear()
        self.education.start_date.clear()
        self.education.end_date.clear()
        self.education.year_of_study.clear()
        self.education.courses.clear()
        
        # Clear personal details
        self.personal_details.id_number.clear()
        self.personal_details.passport_number.clear()
        self.personal_details.nationality.clear()
        self.personal_details.languages.clear()
        
        # Remove all but first work experience and project widgets
        while len(self.work_experience_widgets) > 1:
            self.remove_work_experience(
                self.work_exp_container.itemAt(len(self.work_experience_widgets) - 1).widget(),
                self.work_experience_widgets[-1]
            )
        
        while len(self.project_widgets) > 1:
            self.remove_project(
                self.projects_container.itemAt(len(self.project_widgets) - 1).widget(),
                self.project_widgets[-1]
            )
        
        # Clear remaining widgets
        if self.work_experience_widgets:
            self.work_experience_widgets[0].job_title.clear()
            self.work_experience_widgets[0].company_name.clear()
            self.work_experience_widgets[0].start_date.clear()
            self.work_experience_widgets[0].end_date.clear()
            self.work_experience_widgets[0].location.clear()
            self.work_experience_widgets[0].description.clear()
        
        if self.project_widgets:
            self.project_widgets[0].project_name.clear()
            self.project_widgets[0].affiliation.clear()
            self.project_widgets[0].start_date.clear()
            self.project_widgets[0].end_date.clear()
            self.project_widgets[0].location.clear()
            self.project_widgets[0].description.clear()
    
    def populate_form(self, resume_data):
        """Populate form fields with loaded data"""
        # Clear form first
        self.clear_form()
        
        # Populate personal information
        personal = resume_data.get('personal', {})
        self.name.setText(personal.get('name', ''))
        self.title.setText(personal.get('title', ''))
        self.email.setText(personal.get('email', ''))
        self.phone.setText(personal.get('phone', ''))
        self.location.setText(personal.get('location', ''))
        self.linkedin.setText(personal.get('linkedin', ''))
        self.twitter.setText(personal.get('twitter', ''))
        self.github.setText(personal.get('github', ''))
        
        # Populate objective
        self.objective.setPlainText(resume_data.get('objective', ''))
        
        # Populate skills
        skills = resume_data.get('skills', [])
        skills_text = '\n'.join(skills) if isinstance(skills, list) else str(skills)
        self.skills.setPlainText(skills_text)
        
        # Populate education
        education_data = resume_data.get('education', {})
        self.education.set_data(education_data)
        
        # Populate personal details
        personal_details_data = resume_data.get('personal_details', {})
        self.personal_details.set_data(personal_details_data)
        
        # Populate work experiences
        work_experiences = resume_data.get('work_experience', [])
        for i, work_exp in enumerate(work_experiences):
            if i >= len(self.work_experience_widgets):
                self.add_work_experience()
            self.work_experience_widgets[i].set_data(work_exp)
        
        # Populate projects
        projects = resume_data.get('projects', [])
        for i, project in enumerate(projects):
            if i >= len(self.project_widgets):
                self.add_project()
            self.project_widgets[i].set_data(project)

    def add_work_experience(self):
        """Add a new work experience widget"""
        work_widget = WorkExperienceWidget()
        
        # Create a frame to separate work experiences
        frame = QFrame()
        frame.setFrameStyle(QFrame.Box)
        frame.setLineWidth(1)
        
        frame_layout = QVBoxLayout()
        frame_layout.addWidget(work_widget)
        
        # Add remove button
        if len(self.work_experience_widgets) > 0:  # Don't add remove for first entry
            remove_btn = QPushButton("Remove This Experience")
            remove_btn.setStyleSheet("QPushButton { color: red; }")
            remove_btn.clicked.connect(lambda: self.remove_work_experience(frame, work_widget))
            frame_layout.addWidget(remove_btn)
        
        frame.setLayout(frame_layout)
        
        self.work_experience_widgets.append(work_widget)
        self.work_exp_container.addWidget(frame)
    
    def remove_work_experience(self, frame, widget):
        """Remove a work experience widget"""
        if len(self.work_experience_widgets) > 1:
            self.work_experience_widgets.remove(widget)
            frame.deleteLater()
    
    def add_project(self):
        """Add a new project widget"""
        project_widget = ProjectWidget()
        
        # Create a frame to separate projects
        frame = QFrame()
        frame.setFrameStyle(QFrame.Box)
        frame.setLineWidth(1)
        
        frame_layout = QVBoxLayout()
        frame_layout.addWidget(project_widget)
        
        # Add remove button
        if len(self.project_widgets) > 0:  # Don't add remove for first entry
            remove_btn = QPushButton("Remove This Project")
            remove_btn.setStyleSheet("QPushButton { color: red; }")
            remove_btn.clicked.connect(lambda: self.remove_project(frame, project_widget))
            frame_layout.addWidget(remove_btn)
        
        frame.setLayout(frame_layout)
        
        self.project_widgets.append(project_widget)
        self.projects_container.addWidget(frame)
    
    def remove_project(self, frame, widget):
        """Remove a project widget"""
        if len(self.project_widgets) > 1:
            self.project_widgets.remove(widget)
            frame.deleteLater()
    
    def validate_form(self):
        """Validate that required fields are filled"""
        if not self.name.text().strip():
            QMessageBox.warning(self, "Validation Error", "Name is required!")
            return False
        
        if not self.email.text().strip():
            QMessageBox.warning(self, "Validation Error", "Email is required!")
            return False
        
        # Check if at least one work experience is valid
        valid_work = any(widget.is_valid() for widget in self.work_experience_widgets)
        if not valid_work:
            QMessageBox.warning(self, "Validation Error", "At least one valid work experience is required!")
            return False
        
        # Check if education is valid
        if not self.education.is_valid():
            QMessageBox.warning(self, "Validation Error", "Education information is required!")
            return False
        
        return True
    
    def collect_data(self):
        """Collect all form data into a dictionary"""
        # Collect work experiences
        work_experiences = []
        for widget in self.work_experience_widgets:
            if widget.is_valid():
                work_experiences.append(widget.get_data())
        
        # Collect projects
        projects = []
        for widget in self.project_widgets:
            if widget.is_valid():
                projects.append(widget.get_data())
        
        # Process skills (split by commas or newlines)
        skills_text = self.skills.toPlainText().strip()
        if skills_text:
            # Split by both commas and newlines, then clean up
            skills_list = []
            for line in skills_text.split('\n'):
                if ',' in line:
                    skills_list.extend([skill.strip() for skill in line.split(',') if skill.strip()])
                else:
                    if line.strip():
                        skills_list.append(line.strip())
        else:
            skills_list = []
        
        return {
            'personal': {
                'name': self.name.text().strip(),
                'title': self.title.text().strip(),
                'email': self.email.text().strip(),
                'phone': self.phone.text().strip(),
                'location': self.location.text().strip(),
                'linkedin': self.linkedin.text().strip(),
                'twitter': self.twitter.text().strip(),
                'github': self.github.text().strip()
            },
            'objective': self.objective.toPlainText().strip(),
            'skills': skills_list,
            'work_experience': work_experiences,
            'projects': projects,
            'education': self.education.get_data(),
            'personal_details': self.personal_details.get_data()
        }
    
    def generate_pdf(self):
        """Generate the PDF resume"""
        if not self.validate_form():
            return
        
        try:
            # Get save location from user
            filename, _ = QFileDialog.getSaveFileName(
                self, 
                "Save Resume As", 
                f"Resume_{self.name.text().replace(' ', '_')}.pdf",
                "PDF Files (*.pdf)"
            )
            
            if not filename:
                return  # User cancelled
            
            # Collect form data
            resume_data = self.collect_data()
            
            # Generate PDF
            generator = ResumeGenerator()
            generator.create_resume(resume_data, filename)
            
            QMessageBox.information(
                self, 
                "Success", 
                f"Resume generated successfully!\nSaved to: {filename}"
            )
            
        except Exception as e:
            QMessageBox.critical(
                self, 
                "Error", 
                f"An error occurred while generating the PDF:\n{str(e)}"
            )

def main():
    app = QApplication(sys.argv)
    
    # Set application style
    app.setStyle('Fusion')
    
    # Create and show the main window
    window = ResumeGeneratorApp()
    window.show()
    
    sys.exit(app.exec_())

if __name__ == '__main__':
    main()