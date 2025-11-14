"""
PDF Resume Generator
Generates professional resumes in PDF format using ReportLab
Follows exact specifications for layout, fonts, and styling
"""

from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import cm, mm, inch
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, 
                              Frame, PageTemplate, BaseDocTemplate, FrameBreak,
                              Table, TableStyle)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus.frames import Frame
from reportlab.platypus.flowables import Flowable
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_RIGHT, TA_JUSTIFY
from reportlab.pdfgen import canvas
from reportlab.lib.utils import ImageReader
import os
from datetime import datetime

class ResumeGenerator:
    """Main class for generating PDF resumes"""
    
    def __init__(self):
        self.setup_styles()
    
    def setup_styles(self):
        """Set up paragraph styles for different text elements"""
        self.styles = getSampleStyleSheet()
        
        # Section heading style (12pt, bold, uppercase)
        self.styles.add(ParagraphStyle(
            name='SectionHeading',
            parent=self.styles['Heading2'],
            fontName='Helvetica-Bold',
            fontSize=12,
            spaceAfter=6,
            spaceBefore=12,
            textTransform='uppercase',
            alignment=TA_LEFT,
            textColor=colors.black
        ))
        
        # Job title style (11pt, bold)
        self.styles.add(ParagraphStyle(
            name='JobTitle',
            parent=self.styles['Normal'],
            fontName='Helvetica-Bold',
            fontSize=11,
            spaceAfter=2,
            alignment=TA_LEFT,
            textColor=colors.black
        ))
        
        # Company name style (11pt, blue)
        self.styles.add(ParagraphStyle(
            name='CompanyName',
            parent=self.styles['Normal'],
            fontName='Helvetica',
            fontSize=11,
            spaceAfter=2,
            alignment=TA_LEFT,
            textColor=colors.Color(0.102, 0.302, 0.769)  # Deep blue #1a4dc4
        ))
        
        # Date/location style (9pt, gray, left-aligned)
        self.styles.add(ParagraphStyle(
            name='DateLocation',
            parent=self.styles['Normal'],
            fontName='Helvetica',
            fontSize=9,
            spaceAfter=4,
            alignment=TA_LEFT,  # Changed from TA_RIGHT to TA_LEFT
            textColor=colors.Color(0.333, 0.333, 0.333)  # Gray #555555
        ))
        
        # Description bullet style (9.5pt, black)
        self.styles.add(ParagraphStyle(
            name='BulletText',
            parent=self.styles['Normal'],
            fontName='Helvetica',
            fontSize=9.5,
            spaceAfter=3,
            spaceBefore=0,
            leftIndent=12,
            bulletIndent=6,
            alignment=TA_LEFT,
            textColor=colors.black
        ))
        
        # Skills text style (9.5pt, black)
        self.styles.add(ParagraphStyle(
            name='SkillsText',
            parent=self.styles['Normal'],
            fontName='Helvetica',
            fontSize=9.5,
            spaceAfter=2,
            alignment=TA_LEFT,
            textColor=colors.black
        ))
        
        # Objective text style (9.5pt, justified)
        self.styles.add(ParagraphStyle(
            name='ObjectiveText',
            parent=self.styles['Normal'],
            fontName='Helvetica',
            fontSize=9.5,
            spaceAfter=4,
            alignment=TA_JUSTIFY,
            textColor=colors.black
        ))
        
        # Education degree style (bold)
        self.styles.add(ParagraphStyle(
            name='DegreeName',
            parent=self.styles['Normal'],
            fontName='Helvetica-Bold',
            fontSize=10,
            spaceAfter=2,
            alignment=TA_LEFT,
            textColor=colors.black
        ))
        
        # Education institution style (blue)
        self.styles.add(ParagraphStyle(
            name='InstitutionName',
            parent=self.styles['Normal'],
            fontName='Helvetica',
            fontSize=10,
            spaceAfter=2,
            alignment=TA_LEFT,
            textColor=colors.Color(0.102, 0.302, 0.769)  # Deep blue #1a4dc4
        ))
        
        # Small gray text for education dates
        self.styles.add(ParagraphStyle(
            name='EducationDate',
            parent=self.styles['Normal'],
            fontName='Helvetica',
            fontSize=9,
            spaceAfter=4,
            alignment=TA_LEFT,
            textColor=colors.Color(0.333, 0.333, 0.333)  # Gray #555555
        ))
    
    def create_resume(self, resume_data, output_filename):
        """Create the complete resume PDF"""
        
        # Page dimensions and margins
        page_width, page_height = A4
        left_margin = 1.0 * cm  # Changed from 1.5cm to 1cm
        right_margin = 1.0 * cm  # Changed from 1.5cm to 1cm
        top_margin = 1.8 * cm  # Increased for better header spacing
        bottom_margin = 1.5 * cm
        
        # Calculate header height (approximate)
        header_height = 3.5 * cm
        
        # Calculate content area
        content_top = page_height - top_margin - header_height
        content_height = content_top - bottom_margin
        
        # Column widths (65% left, 35% right)
        total_content_width = page_width - left_margin - right_margin
        left_column_width = total_content_width * 0.65
        right_column_width = total_content_width * 0.35
        column_gap = 0.5 * cm
        
        # Adjust for gap
        left_column_width -= column_gap / 2
        right_column_width -= column_gap / 2
        
        # Define frames for two-column layout
        left_frame = Frame(
            left_margin, 
            bottom_margin,
            left_column_width, 
            content_height,
            leftPadding=0, 
            rightPadding=0, 
            topPadding=0, 
            bottomPadding=0,
            id='left_column'
        )
        
        right_frame = Frame(
            left_margin + left_column_width + column_gap, 
            bottom_margin,
            right_column_width, 
            content_height,
            leftPadding=0, 
            rightPadding=0, 
            topPadding=0, 
            bottomPadding=0,
            id='right_column'
        )
        
        # Create custom document template
        doc = BaseDocTemplate(
            output_filename,
            pagesize=A4,
            leftMargin=left_margin,
            rightMargin=right_margin,
            topMargin=top_margin,
            bottomMargin=bottom_margin
        )
        
        # Create page template with header and document border
        def draw_header_footer(canvas, doc):
            # Set resume data and draw header using the existing canvas
            canvas.set_resume_data = lambda data: setattr(canvas, 'resume_data', data)
            canvas.set_resume_data(resume_data)
            
            # Add draw_header method to canvas
            def draw_header():
                if not hasattr(canvas, 'resume_data') or not canvas.resume_data:
                    return
                
                personal = canvas.resume_data['personal']
                
                # Page dimensions
                page_width, page_height = A4
                
                # Margins
                left_margin = 1.0 * cm  # Changed from 1.5cm to 1cm
                right_margin = 1.0 * cm  # Changed from 1.5cm to 1cm
                top_margin = 1.2 * cm
                
                # Calculate usable width
                usable_width = page_width - left_margin - right_margin
                
                # Start from top
                y_pos = page_height - top_margin
                
                # Name (24pt, bold, uppercase, left-aligned)
                canvas.setFont("Helvetica-Bold", 24)
                name = personal['name'].upper()
                canvas.drawString(left_margin, y_pos, name)  # Left-aligned
                y_pos -= 8 * mm  # Space after name
                
                # Professional Title (14pt, blue, left-aligned)
                if personal['title']:
                    canvas.setFillColor(colors.Color(0.102, 0.302, 0.769))  # Deep blue #1a4dc4
                    canvas.setFont("Helvetica", 14)
                    title = personal['title']
                    canvas.drawString(left_margin, y_pos, title)  # Left-aligned
                    y_pos -= 10 * mm  # More space after title
                
                # Reset color to black
                canvas.setFillColor(colors.black)
                
                # Contact Information (10pt, left-aligned, two lines)
                canvas.setFont("Helvetica", 10)
                
                # First line: email, phone, location
                contact_line1 = []
                if personal['email']:
                    contact_line1.append(personal['email'])
                if personal['phone']:
                    contact_line1.append(personal['phone'])
                if personal['location']:
                    contact_line1.append(personal['location'])
                
                if contact_line1:
                    line1_text = "   •   ".join(contact_line1)
                    canvas.drawString(left_margin, y_pos, line1_text)
                    y_pos -= 4 * mm  # Space between contact lines
                
                # Second line: LinkedIn, Twitter, GitHub
                contact_line2 = []
                if personal['linkedin']:
                    contact_line2.append(f"LinkedIn: {personal['linkedin']}")
                if personal['twitter']:
                    contact_line2.append(f"Twitter: {personal['twitter']}")
                if personal['github']:
                    contact_line2.append(f"GitHub: {personal['github']}")
                
                if contact_line2:
                    line2_text = "   •   ".join(contact_line2)
                    canvas.drawString(left_margin, y_pos, line2_text)
                    y_pos -= 8 * mm  # Space after contact
                
                # Draw horizontal line separator
                canvas.setLineWidth(1.5)
                line_start_x = left_margin + 1.0 * cm  # Adjusted for new margins
                line_end_x = page_width - right_margin - 1.0 * cm  # Adjusted for new margins
                y_pos -= 2 * mm
                canvas.line(line_start_x, y_pos, line_end_x, y_pos)
                
                return y_pos - 5 * mm  # Return position after header for content start
            
            canvas.draw_header = draw_header
            canvas.draw_header()
            
            # Draw document border
            def draw_document_border():
                page_width, page_height = A4
                border_margin = 0.5 * cm  # 5mm border from edge
                
                canvas.setStrokeColor(colors.black)
                canvas.setLineWidth(1.0)  # Medium border thickness
                canvas.rect(
                    border_margin, 
                    border_margin, 
                    page_width - 2 * border_margin, 
                    page_height - 2 * border_margin, 
                    stroke=1, 
                    fill=0
                )
            
            draw_document_border()
        
        # Page template with both frames
        page_template = PageTemplate(
            id='two_column',
            frames=[left_frame, right_frame],
            onPage=draw_header_footer
        )
        doc.addPageTemplates([page_template])
        
        # Build content for both columns
        story = []
        
        # LEFT COLUMN CONTENT
        
        # Work Experience Section
        if resume_data['work_experience']:
            # Add section title with underline
            story.append(Paragraph("<u>WORK EXPERIENCE</u>", self.styles['SectionHeading']))
            story.append(Spacer(1, 3*mm))
            
            for i, exp in enumerate(resume_data['work_experience']):
                if i > 0:
                    story.append(Spacer(1, 3*mm))  # Space between jobs
                
                # Job title
                story.append(Paragraph(exp['job_title'], self.styles['JobTitle']))
                
                # Company name
                story.append(Paragraph(exp['company_name'], self.styles['CompanyName']))
                
                # Date range and location
                date_location = f"{exp['start_date']} – {exp['end_date']}"
                if exp['location']:
                    date_location += f" • {exp['location']}"
                story.append(Paragraph(date_location, self.styles['DateLocation']))
                
                # Description bullets
                for bullet in exp['description']:
                    story.append(Paragraph(f"• {bullet}", self.styles['BulletText']))
            
            story.append(Spacer(1, 8*mm))  # Space after section
        
        # Projects Section
        if resume_data['projects']:
            # Add section title with underline
            story.append(Paragraph("<u>PROJECTS</u>", self.styles['SectionHeading']))
            story.append(Spacer(1, 3*mm))
            
            for i, project in enumerate(resume_data['projects']):
                if i > 0:
                    story.append(Spacer(1, 3*mm))  # Space between projects
                
                # Project name
                story.append(Paragraph(project['project_name'], self.styles['JobTitle']))
                
                # Affiliation
                if project['affiliation']:
                    story.append(Paragraph(f"<i>{project['affiliation']}</i>", self.styles['Normal']))
                
                # Date and location
                date_location = ""
                if project['start_date'] and project['end_date']:
                    date_location = f"{project['start_date']} – {project['end_date']}"
                if project['location']:
                    if date_location:
                        date_location += f" • {project['location']}"
                    else:
                        date_location = project['location']
                
                if date_location:
                    story.append(Paragraph(date_location, self.styles['DateLocation']))
                
                # Description bullets
                for bullet in project['description']:
                    story.append(Paragraph(f"• {bullet}", self.styles['BulletText']))
            
            story.append(Spacer(1, 8*mm))  # Space after section
        
        # Skills Section
        if resume_data['skills']:
            # Add section title with underline
            story.append(Paragraph("<u>SKILLS</u>", self.styles['SectionHeading']))
            story.append(Spacer(1, 3*mm))
            
            # Create two-column skill list using table for proper alignment
            skills = resume_data['skills']
            mid_point = (len(skills) + 1) // 2
            
            # Create table data
            table_data = []
            for i in range(mid_point):
                left_skill = f"• {skills[i]}"
                right_skill = f"• {skills[i + mid_point]}" if i + mid_point < len(skills) else ""
                table_data.append([left_skill, right_skill])
            
            # Create table with appropriate column widths for left frame (65% of page)
            # Available width in left column is approximately 11cm, so use 5.2cm per column
            skills_table = Table(table_data, colWidths=[5.2*cm, 5.2*cm])
            skills_table.setStyle(TableStyle([
                ('FONTNAME', (0, 0), (-1, -1), 'Helvetica'),
                ('FONTSIZE', (0, 0), (-1, -1), 9.5),
                ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
                ('VALIGN', (0, 0), (-1, -1), 'TOP'),
                ('LEFTPADDING', (0, 0), (-1, -1), 0),
                ('RIGHTPADDING', (0, 0), (-1, -1), 0),
                ('TOPPADDING', (0, 0), (-1, -1), 1),
                ('BOTTOMPADDING', (0, 0), (-1, -1), 1),
            ]))
            
            story.append(skills_table)
            story.append(Spacer(1, 8*mm))  # Space after section
        
        # Frame break to move to right column
        story.append(FrameBreak())
        
        # RIGHT COLUMN CONTENT
        
        # Objective Section
        if resume_data['objective']:
            # Add section title with underline
            story.append(Paragraph("<u>OBJECTIVE</u>", self.styles['SectionHeading']))
            story.append(Spacer(1, 3*mm))
            story.append(Paragraph(resume_data['objective'], self.styles['ObjectiveText']))
            story.append(Spacer(1, 8*mm))  # Space after section
        
        # Education Section
        education = resume_data['education']
        if education['degree'] and education['institution']:
            # Add section title with underline
            story.append(Paragraph("<u>EDUCATION</u>", self.styles['SectionHeading']))
            story.append(Spacer(1, 3*mm))
            
            # Degree name
            story.append(Paragraph(education['degree'], self.styles['DegreeName']))
            
            # Institution
            story.append(Paragraph(education['institution'], self.styles['InstitutionName']))
            
            # Dates
            if education['start_date'] and education['end_date']:
                date_range = f"{education['start_date']} – {education['end_date']}"
                story.append(Paragraph(date_range, self.styles['EducationDate']))
            
            # Year of study
            if education.get('year_of_study'):
                story.append(Paragraph(education['year_of_study'], self.styles['EducationDate']))
            
            # Relevant courses
            if education['courses']:
                story.append(Spacer(1, 2*mm))
                for course in education['courses']:
                    story.append(Paragraph(f"• {course}", self.styles['BulletText']))
        
        # Personal Details Section
        personal_details = resume_data.get('personal_details', {})
        if personal_details and any(personal_details.values()):
            story.append(Spacer(1, 8*mm))  # Space before section
            story.append(Paragraph("<u>PERSONAL DETAILS</u>", self.styles['SectionHeading']))
            story.append(Spacer(1, 3*mm))
            
            # ID Number
            if personal_details.get('id_number'):
                story.append(Paragraph(f"<b>ID Number:</b> {personal_details['id_number']}", self.styles['ObjectiveText']))
            
            # Passport Number
            if personal_details.get('passport_number'):
                story.append(Paragraph(f"<b>Passport:</b> {personal_details['passport_number']}", self.styles['ObjectiveText']))
            
            # Nationality
            if personal_details.get('nationality'):
                story.append(Paragraph(f"<b>Nationality:</b> {personal_details['nationality']}", self.styles['ObjectiveText']))
            
            # Languages
            if personal_details.get('languages'):
                languages_text = ", ".join(personal_details['languages'])
                story.append(Paragraph(f"<b>Languages:</b> {languages_text}", self.styles['ObjectiveText']))
        
        # Build the PDF
        doc.build(story)

# Test function
def test_resume_generation():
    """Test the resume generator with sample data"""
    sample_data = {
        'personal': {
            'name': 'DINO J ALMIRALL',
            'title': 'SPACE Engineering',
            'email': 'dino@example.com',
            'phone': '+1 (555) 123-4567',
            'location': 'San Francisco, CA',
            'linkedin': 'linkedin.com/in/dino',
            'twitter': '@dino_twitter',
            'github': 'github.com/dino'
        },
        'objective': 'Passionate space engineer with expertise in satellite systems and embedded programming. Seeking to contribute to innovative aerospace projects that push the boundaries of technology.',
        'skills': [
            'Linux & Software Servers',
            'PCB Design (KiCad)',
            'C++ / Python Programming',
            'SQL / CAD / Problem Solving',
            'Satellite Communication',
            'Embedded Systems',
            'RF Engineering',
            'Project Management'
        ],
        'work_experience': [
            {
                'job_title': 'Satellite Systems Engineer',
                'company_name': 'SpaceX',
                'start_date': 'Jan 2022',
                'end_date': 'Present',
                'location': 'Hawthorne, CA',
                'description': [
                    'Designed and implemented satellite communication protocols for Starlink constellation',
                    'Optimized power management systems reducing consumption by 15%',
                    'Led cross-functional team of 8 engineers in payload integration projects'
                ]
            },
            {
                'job_title': 'Embedded Software Developer',
                'company_name': 'Blue Origin',
                'start_date': 'Jun 2020',
                'end_date': 'Dec 2021',
                'location': 'Seattle, WA',
                'description': [
                    'Developed flight control software for New Shepard vehicle systems',
                    'Maintained and configured 24 Raspberry Pi terminals, ensuring lab reliability',
                    'Implemented real-time data acquisition systems for telemetry analysis'
                ]
            }
        ],
        'projects': [
            {
                'project_name': 'Carbon Monoxide CubeSat',
                'affiliation': 'Nust Student Lab',
                'start_date': 'Sep 2019',
                'end_date': 'May 2020',
                'location': 'University Campus',
                'description': [
                    'Designed a carbon monoxide sensing CubeSat with GSM communication',
                    'Developed custom PCB for sensor integration and data transmission',
                    'Successfully tested prototype in simulated space environment'
                ]
            }
        ],
        'education': {
            'degree': 'Bachelor of Science in Electrical Engineering',
            'institution': 'National University of Science and Technology',
            'start_date': 'Sep 2020',
            'end_date': 'Current',
            'courses': [
                'Microwave Communication',
                'Digital Signal Processing',
                'Advanced Electrical Practice',
                'Satellite Systems Design'
            ]
        }
    }
    
    generator = ResumeGenerator()
    generator.create_resume(sample_data, 'test_resume.pdf')
    print("Test resume generated: test_resume.pdf")

if __name__ == '__main__':
    test_resume_generation()