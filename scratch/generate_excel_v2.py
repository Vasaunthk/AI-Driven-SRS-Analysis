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
    
    # Content rows - expanded to 7 cases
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
        ],
        [
            "Seamless integration of the FastAPI backend with the NLP engine service ensuring clean separation of concerns.",
            "Dependency issues encountered downloading the en_core_web_sm Spacy model in restricted build environments.",
            "Package the required Spacy NLP models directly into the Docker image or provide an offline fallback mechanism natively.",
            "Update the deployment script to pre-fetch NLP models during the Docker build phase to prevent runtime downloads."
        ],
        [
            "CORS middleware configuration allowed immediate and smooth integration between the separate frontend and backend apps.",
            "Some API endpoints (like /api/history) took longer to structure correctly due to evolving relational database schemas.",
            "Implement Alembic for robust database migration tracking moving forward to handle schema changes gracefully.",
            "Introduce database migration scripts into the Sprint 3 backlog and establish a clear database versioning standard."
        ],
        [
            "Setting up modular FastAPI routers (documents, analysis, history, auth) kept the main application entry point extremely clean.",
            "Lack of comprehensive unit tests for the segment_requirements function initially led to minor edge case bugs.",
            "Adopt a test-driven development (TDD) approach specifically for core NLP feature extraction moving forward.",
            "Write comprehensive pytest test suites specifically targeting edge cases in NLPEngine.compare_documents()."
        ],
        [
            "Successful initial creation of the database models and automated table generation using SQLAlchemy base metadata.",
            "Error handling for unreadable or corrupted PDFs wasn't user-friendly initially, returning generic server errors.",
            "Improve exception handling in the upload route to return highly specific, actionable error messages for end-users.",
            "Standardize custom HTTP exception responses across all FastAPI routers to ensure consistent frontend handling."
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
                
    wb.save('Sprint2_Retrospective_V2.xlsx')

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
    
    # Expanded Test Cases (15 cases covering the backend and features)
    data = [
        [
            "Upload Document (US#7)",
            "TC-01: Verify document upload with valid formats (.docx, .pdf, .txt)",
            "1. Login as Product Owner.\n2. Navigate to Document Upload page.\n3. Select a valid .docx file and click Upload.",
            "System validates file format, stores it securely via the /api/documents endpoint, and displays success.",
            "System validated the format, stored securely, and displayed the success message.",
            "Pass",
            "Tested with .pdf, .docx, and .txt files successfully."
        ],
        [
            "Upload Document (US#7)",
            "TC-02: Verify document upload behavior with an invalid format",
            "1. Login to the system.\n2. Navigate to Document Upload page.\n3. Select an unsupported file (.jpg) and click Upload.",
            "System rejects the file immediately and shows an 'Unsupported format' error message.",
            "System rejected the file and showed the 'Unsupported format' error correctly.",
            "Pass",
            "Error message is clear, user-friendly, and prevents system crashes."
        ],
        [
            "Upload Document (US#7)",
            "TC-03: Verify system handles large document sizes gracefully",
            "1. Navigate to Document Upload page.\n2. Select a valid PDF file larger than 10MB.\n3. Click Upload.",
            "System should upload the document successfully or return a predefined size-limit error.",
            "System uploaded the 12MB document successfully without timing out.",
            "Pass",
            "Processing time was slightly longer but within acceptable bounds."
        ],
        [
            "Requirement Detection (US#4)",
            "TC-04: Verify detection logic for modified requirements",
            "1. Upload previous and current versions of a requirement document.\n2. Trigger comparison analysis.",
            "System correctly identifies modified text using TF-IDF and Cosine Similarity thresholds.",
            "System correctly identified modified text and highlighted it in the analytical results.",
            "Pass",
            "Cosine similarity threshold correctly distinguished minor edits."
        ],
        [
            "Requirement Detection (US#4)",
            "TC-05: Verify detection of added and deleted requirements",
            "1. Upload two document versions with explicitly new and removed sections.\n2. Trigger comparison.",
            "System lists newly added requirements under 'Added' category and missing ones under 'Deleted'.",
            "System listed newly added and deleted requirements accurately in distinct views.",
            "Pass",
            "Edge cases with minor formatting changes were handled seamlessly."
        ],
        [
            "Requirement Detection (US#4)",
            "TC-06: Verify NLP engine correctly handles empty documents",
            "1. Initiate comparison using NLPEngine.compare_documents with one empty string.\n2. Review output.",
            "System returns all requirements as 'Added' (if old is empty) or 'Deleted' (if new is empty).",
            "System accurately assigned all items to 'Added' or 'Deleted' arrays.",
            "Pass",
            "Verified backend logic edge cases."
        ],
        [
            "Requirement Detection (US#4)",
            "TC-07: Verify Cosine Similarity threshold categorizes identical items",
            "1. Upload two identical documents.\n2. Trigger the comparison analysis process.",
            "System identifies all requirements as identical (score > 0.99) and returns empty modified arrays.",
            "System correctly bypassed identical requirements, returning zero modifications.",
            "Pass",
            "Performance optimized by skipping identical string comparisons."
        ],
        [
            "View Change Summary (US#5)",
            "TC-08: Verify quantified summary report generation",
            "1. Complete a document comparison.\n2. Navigate to the Requirements Summary Report view.",
            "System displays an aggregated report showing exact numerical counts of added, modified, deleted.",
            "System displayed the aggregated summary report with the correct statistical counts.",
            "Pass",
            "Visual metrics and quantifiable charts render correctly."
        ],
        [
            "View Change Summary (US#5)",
            "TC-09: Verify JSON payload from /api/analysis router",
            "1. Make a direct API request to the /api/analysis endpoint with valid document IDs.",
            "API returns a structured JSON payload containing 'added', 'deleted', and 'modified' arrays.",
            "API returned the correctly structured dictionary payload.",
            "Pass",
            "FastAPI backend responds correctly to frontend requests."
        ],
        [
            "History Retrieval (US#5)",
            "TC-10: Verify history router retrieves past analysis",
            "1. Send a GET request to /api/history endpoint.\n2. Verify the list of past analyses.",
            "Endpoint returns a list of previously performed document comparisons for the logged-in user.",
            "Endpoint successfully returned a chronological list of historical comparisons.",
            "Pass",
            "Data correctly fetched via SQLAlchemy models."
        ],
        [
            "Monitor Sprint Progress (US#8)",
            "TC-11: Verify real-time task tracking functionality",
            "1. Login as Scrum Master.\n2. Open Sprint Progress dashboard.\n3. Mark a task as complete.",
            "Dashboard updates in real-time, recalculating sprint velocity and overall completion percentage.",
            "Dashboard updated in real-time with accurately recalculated velocity and progress.",
            "Pass",
            "WebSocket connection is stable."
        ],
        [
            "Monitor Sprint Progress (US#8)",
            "TC-12: Verify dashboard handles empty sprint state",
            "1. Initialize a new sprint with zero tasks assigned.\n2. Open Sprint Progress dashboard.",
            "Dashboard renders correctly with 0% progress, without throwing divide-by-zero errors.",
            "Dashboard rendered correctly showing 0 assigned tasks and 0 velocity.",
            "Pass",
            "Frontend gracefully handles empty data states."
        ],
        [
            "Authentication",
            "TC-13: Verify access to protected /api/documents",
            "1. Attempt to access /api/documents without a valid authorization token.",
            "System denies access and returns an HTTP 401 Unauthorized status code.",
            "System successfully returned 401 Unauthorized error.",
            "Pass",
            "Authentication middleware is functioning correctly."
        ],
        [
            "Authentication",
            "TC-14: Verify secure login mechanism",
            "1. Provide valid username and password to /api/auth login endpoint.",
            "System authenticates the user and returns a valid JWT session token.",
            "System successfully authenticated and returned the JWT token.",
            "Pass",
            "Token generation is secure."
        ],
        [
            "System Health",
            "TC-15: Verify FastAPI health check endpoint",
            "1. Send a GET request to the root ('/') endpoint of the API.",
            "System returns status 'ok' and 'SRS Analysis API is running.' message.",
            "System returned 200 OK and correct JSON status payload.",
            "Pass",
            "Useful for monitoring backend uptime."
        ]
    ]
    
    for r_idx, row_data in enumerate(data, 3):
        ws.row_dimensions[r_idx].height = 95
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
                
    wb.save('Sprint2_Functional_Test_Cases_V2.xlsx')

create_retrospective()
create_ftc()
