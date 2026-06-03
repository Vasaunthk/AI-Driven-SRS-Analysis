import openpyxl
from openpyxl.styles import Font, Alignment, PatternFill, Border, Side

def create_retrospective():
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Sprint Retrospective"
    
    # Define styles
    title_font = Font(name='Calibri', size=16, bold=True, color='FFFFFF')
    header_font = Font(name='Calibri', size=12, bold=True, color='FFFFFF')
    content_font = Font(name='Calibri', size=11)
    
    title_fill = PatternFill(start_color='203764', end_color='203764', fill_type='solid')
    header_fill = PatternFill(start_color='4472C4', end_color='4472C4', fill_type='solid')
    alt_fill = PatternFill(start_color='D9E1F2', end_color='D9E1F2', fill_type='solid')
    
    thin_border = Border(left=Side(style='thin'), right=Side(style='thin'), 
                         top=Side(style='thin'), bottom=Side(style='thin'))
    
    align_center = Alignment(horizontal='center', vertical='center', wrap_text=True)
    align_left = Alignment(horizontal='left', vertical='top', wrap_text=True)
    
    # Title
    ws.merge_cells('A1:D1')
    title_cell = ws['A1']
    title_cell.value = "SPRINT 2 RETROSPECTIVE"
    title_cell.font = title_font
    title_cell.fill = title_fill
    title_cell.alignment = align_center
    title_cell.border = thin_border
    ws.row_dimensions[1].height = 45
    
    # Headers
    headers = ["What went well", "What went poorly", "What ideas do you have", "How should we take action"]
    for col, header in enumerate(headers, 1):
        cell = ws.cell(row=2, column=col)
        cell.value = header
        cell.font = header_font
        cell.fill = header_fill
        cell.alignment = align_center
        cell.border = thin_border
        
    ws.row_dimensions[2].height = 30
    ws.column_dimensions['A'].width = 40
    ws.column_dimensions['B'].width = 40
    ws.column_dimensions['C'].width = 40
    ws.column_dimensions['D'].width = 40
    
    # Content rows
    data = [
        [
            "Successful implementation of TF-IDF vectorization and Cosine Similarity for the requirement change detection logic (US#4).",
            "Initial struggles with formatting consistency across different uploaded document types, especially raw text extraction from PDFs.",
            "Introduce caching for document comparison results to speed up the rendering of the summary view (US#5).",
            "Allocate research tasks in Sprint 3 to evaluate robust OCR libraries (like Tesseract) for handling complex scanned PDFs."
        ],
        [
            "Document upload functionality (US#7) supports major formats (.pdf, .docx, .txt) with robust and accurate format validation.",
            "Integration of the requirement change summary view took longer than estimated due to frontend UI complexities and charting logic.",
            "Add advanced optical character recognition (OCR) capabilities for scanned PDF requirement documents to prevent missing text entirely.",
            "Implement Redis caching for the requirement change summary backend endpoints to significantly reduce payload load times."
        ],
        [
            "Real-time dashboard for Scrum Masters (US#8) is providing accurate velocity tracking and reliable progress monitoring without lag.",
            "Occasional latency spikes were observed on the backend when processing and comparing very large .docx requirement files simultaneously.",
            "Expand the real-time tracking dashboard to include individual developer progress metrics and automated project blocker alerts.",
            "Hold a brief alignment session with Scrum Masters to refine the exact metrics displayed on the progress monitoring dashboard."
        ]
    ]
    
    for r_idx, row_data in enumerate(data, 3):
        ws.row_dimensions[r_idx].height = 90
        for c_idx, cell_value in enumerate(row_data, 1):
            cell = ws.cell(row=r_idx, column=c_idx)
            cell.value = cell_value
            cell.font = content_font
            cell.alignment = align_left
            cell.border = thin_border
            if r_idx % 2 == 0:
                cell.fill = alt_fill
                
    wb.save('Sprint2_Retrospective.xlsx')

def create_ftc():
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Functional Test Cases"
    
    # Define styles
    title_font = Font(name='Calibri', size=16, bold=True, color='FFFFFF')
    header_font = Font(name='Calibri', size=12, bold=True, color='FFFFFF')
    content_font = Font(name='Calibri', size=11)
    
    title_fill = PatternFill(start_color='1F4E78', end_color='1F4E78', fill_type='solid')
    header_fill = PatternFill(start_color='2F75B5', end_color='2F75B5', fill_type='solid')
    alt_fill = PatternFill(start_color='DDEBF7', end_color='DDEBF7', fill_type='solid')
    pass_fill = PatternFill(start_color='C6EFCE', end_color='C6EFCE', fill_type='solid')
    pass_font = Font(name='Calibri', size=11, bold=True, color='006100')
    
    thin_border = Border(left=Side(style='thin'), right=Side(style='thin'), 
                         top=Side(style='thin'), bottom=Side(style='thin'))
    
    align_center = Alignment(horizontal='center', vertical='center', wrap_text=True)
    align_left = Alignment(horizontal='left', vertical='top', wrap_text=True)
    align_center_top = Alignment(horizontal='center', vertical='top', wrap_text=True)
    
    # Title
    ws.merge_cells('A1:G1')
    title_cell = ws['A1']
    title_cell.value = "SPRINT 2 FUNCTIONAL TEST CASES"
    title_cell.font = title_font
    title_cell.fill = title_fill
    title_cell.alignment = align_center
    title_cell.border = thin_border
    ws.row_dimensions[1].height = 45
    
    # Headers
    headers = ["Feature", "Test Case", "Steps to execute test case", "Expected Output", "Actual Output", "Status", "More Information"]
    for col, header in enumerate(headers, 1):
        cell = ws.cell(row=2, column=col)
        cell.value = header
        cell.font = header_font
        cell.fill = header_fill
        cell.alignment = align_center
        cell.border = thin_border
        
    ws.row_dimensions[2].height = 40
    ws.column_dimensions['A'].width = 25
    ws.column_dimensions['B'].width = 30
    ws.column_dimensions['C'].width = 40
    ws.column_dimensions['D'].width = 35
    ws.column_dimensions['E'].width = 35
    ws.column_dimensions['F'].width = 15
    ws.column_dimensions['G'].width = 30
    
    data = [
        [
            "Upload Requirement Document Versions (US#7)",
            "TC-01: Verify document upload with valid formats (.docx, .pdf, .txt)",
            "1. Login as Product Owner.\n2. Navigate to the Document Upload page.\n3. Select a valid .docx file and click Upload.",
            "System validates the file format, stores it securely, and displays a success confirmation message.",
            "System validated the format, stored securely, and displayed the success message.",
            "Pass",
            "Tested with .pdf, .docx, and .txt files successfully without data loss."
        ],
        [
            "Upload Requirement Document Versions (US#7)",
            "TC-02: Verify document upload behavior with an invalid format",
            "1. Login to the system.\n2. Navigate to the Document Upload page.\n3. Select an unsupported file (.jpg) and click Upload.",
            "System rejects the file immediately and shows an 'Unsupported format' error message.",
            "System rejected the file and showed the 'Unsupported format' error correctly.",
            "Pass",
            "Error message is clear, user-friendly, and prevents system crashes."
        ],
        [
            "Requirement Change Detection (US#4)",
            "TC-03: Verify detection logic for modified requirements",
            "1. Upload previous and current versions of a requirement document.\n2. Trigger the comparison analysis process.",
            "System correctly identifies and highlights the modified text sections using TF-IDF and Cosine Similarity.",
            "System correctly identified modified text and highlighted it in the analytical results.",
            "Pass",
            "High accuracy was observed in cosine similarity thresholding and string matching."
        ],
        [
            "Requirement Change Detection (US#4)",
            "TC-04: Verify detection of added and deleted requirements",
            "1. Upload two document versions with explicitly new and removed sections.\n2. Trigger the comparison.",
            "System lists all newly added requirements under the 'Added' category and missing ones under 'Deleted'.",
            "System listed newly added and deleted requirements accurately in distinct views.",
            "Pass",
            "Edge cases with minor formatting or spacing changes were handled seamlessly."
        ],
        [
            "View Requirement Change Summary (US#5)",
            "TC-05: Verify quantified summary report generation and presentation",
            "1. Complete a document comparison analysis.\n2. Navigate to the Requirements Summary Report view.",
            "System displays an aggregated report showing exact numerical counts of added, modified, and deleted requirements.",
            "System displayed the aggregated summary report with the correct statistical counts.",
            "Pass",
            "Visual metrics and quantifiable charts render correctly for the stakeholders."
        ],
        [
            "Monitor Sprint Progress (US#8)",
            "TC-06: Verify real-time task tracking functionality for Scrum Master",
            "1. Login as Scrum Master.\n2. Open Sprint Progress dashboard.\n3. Mark an ongoing task as complete.",
            "Dashboard updates in real-time, recalculating sprint velocity, delays, and overall task completion percentage.",
            "Dashboard updated in real-time with accurately recalculated velocity and progress.",
            "Pass",
            "Real-time websocket connection is stable, responsive, and updates across clients."
        ]
    ]
    
    for r_idx, row_data in enumerate(data, 3):
        ws.row_dimensions[r_idx].height = 100
        for c_idx, cell_value in enumerate(row_data, 1):
            cell = ws.cell(row=r_idx, column=c_idx)
            cell.value = cell_value
            cell.font = content_font
            cell.alignment = align_left
            cell.border = thin_border
            
            if r_idx % 2 == 0:
                cell.fill = alt_fill
                
            if c_idx == 6:  # Status column
                cell.fill = pass_fill
                cell.font = pass_font
                cell.alignment = align_center_top
                
    wb.save('Sprint2_Functional_Test_Cases.xlsx')

create_retrospective()
create_ftc()
