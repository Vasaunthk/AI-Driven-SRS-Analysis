import openpyxl
from openpyxl.styles import (
    Font, PatternFill, Alignment, Border, Side
)
from openpyxl.utils import get_column_letter

# ─── Color Palette (matching sample) ───────────────────────────────────────────
DARK_NAVY    = "FF1A3C5E"   # Row 1 title background
MED_BLUE     = "FF2E6DA4"   # Column headers background
SECTION_TEAL = "FF17A589"   # Section header background (teal/green)
ALT_ROW_BLUE = "FFD6EAF8"   # Alternating light blue row
WHITE        = "FFFFFFFF"   # White row
PASS_GREEN   = "FFD5F5E3"   # Green tint for Pass cells
TEXT_WHITE   = "FFFFFFFF"   # White text
TEXT_DARK    = "FF1C2833"   # Near-black text for data rows

# ─── Helper: make a Side object for borders ────────────────────────────────────
THIN_SIDE  = Side(style="thin",   color="FFAAB7C4")
THICK_SIDE = Side(style="medium", color="FF2E6DA4")

def thin_border():
    return Border(left=THIN_SIDE, right=THIN_SIDE,
                  top=THIN_SIDE,  bottom=THIN_SIDE)

def thick_bottom_border():
    return Border(left=THIN_SIDE,  right=THIN_SIDE,
                  top=THIN_SIDE,   bottom=THICK_SIDE)

# ─── Helper: apply title row style (Row 1) ────────────────────────────────────
def style_title(cell, text):
    cell.value = text
    cell.font  = Font(name="Arial", bold=True, size=12, color=TEXT_WHITE)
    cell.fill  = PatternFill("solid", fgColor=DARK_NAVY)
    cell.alignment = Alignment(horizontal="center", vertical="center",
                                wrap_text=True)

# ─── Helper: apply column-header row style (Row 2) ────────────────────────────
def style_col_header(cell, text):
    cell.value = text
    cell.font  = Font(name="Arial", bold=True, size=10, color=TEXT_WHITE)
    cell.fill  = PatternFill("solid", fgColor=MED_BLUE)
    cell.alignment = Alignment(horizontal="center", vertical="center",
                                wrap_text=True)
    cell.border = thick_bottom_border()

# ─── Helper: apply section-header row style ───────────────────────────────────
def style_section(cell, text):
    cell.value = text
    cell.font  = Font(name="Arial", bold=True, size=10, color=TEXT_WHITE)
    cell.fill  = PatternFill("solid", fgColor=SECTION_TEAL)
    cell.alignment = Alignment(horizontal="left", vertical="center",
                                wrap_text=False)
    cell.border = thin_border()

# ─── Helper: apply a data row ─────────────────────────────────────────────────
def style_data_cell(cell, text, is_alt=False, is_pass=False):
    cell.value = text
    cell.font  = Font(name="Arial", size=9, color=TEXT_DARK)
    if is_pass:
        cell.fill = PatternFill("solid", fgColor=PASS_GREEN)
    elif is_alt:
        cell.fill = PatternFill("solid", fgColor=ALT_ROW_BLUE)
    else:
        cell.fill = PatternFill("solid", fgColor=WHITE)
    cell.alignment = Alignment(horizontal="left", vertical="top",
                                wrap_text=True)
    cell.border = thin_border()


# ═══════════════════════════════════════════════════════════════════════════════
#   TEST CASE DATA  — SRS Change Analysis System  (Sprint 2)
# ═══════════════════════════════════════════════════════════════════════════════

TITLE = "SRS Change Analysis System — Test Case Document (Sprint 2)"

HEADERS = [
    "Test Case ID",
    "Test Case Title",
    "Test Steps",
    "Expected Result",
    "Actual Result",
    "Status",
    "Notes / Edge Cases",
]

# Structure:
#   ("section", "Section Name")               → teal merged section header
#   ("tc", TC_ID, Title, Steps, Expected, Actual, Status, Notes)
ROWS = [

    # ── 1. User Authentication & Account Management ──────────────────────────
    ("section", "1. User Authentication & Account Management"),

    ("tc", "TC-01", "User Registration with Valid Email",
     "1. Navigate to the Sign Up page.\n2. Enter a valid email and a strong password.\n3. Click 'Sign Up'.",
     "Account is created successfully. User receives a JWT token and is redirected to the dashboard. Email stored with bcrypt-hashed password.",
     "Account created; dashboard loaded with valid JWT.",
     "Pass",
     "Verify bcrypt salt rounds are >= 12. Confirm no plain-text password is stored in the DB."),

    ("tc", "TC-02", "User Registration with Duplicate Email",
     "1. Register an account with email 'test@example.com'.\n2. Attempt to register again with the same email.",
     "System returns HTTP 400 with message: 'Email already registered.' No duplicate user is created in the database.",
     "400 error returned; existing user record intact.",
     "Pass",
     "Confirm that error message does not expose DB details or user ID."),

    ("tc", "TC-03", "User Login with Valid Credentials",
     "1. Navigate to the Login page.\n2. Enter a registered email and correct password.\n3. Click 'Login'.",
     "Login succeeds. API returns a JWT access token valid for 24 hours. User is redirected to the main Analysis dashboard.",
     "Token received; dashboard accessible.",
     "Pass",
     "Verify token expiry is set to 24 hours per create_access_token(). Confirm HS256 algorithm is used."),

    ("tc", "TC-04", "User Login with Invalid Password",
     "1. Navigate to Login page.\n2. Enter a registered email with incorrect password.\n3. Click 'Login'.",
     "System returns HTTP 401 with message: 'Invalid email or password.' No token is issued.",
     "401 error returned; no token issued.",
     "Pass",
     "Generic error prevents user enumeration. Confirm response time is consistent regardless of whether email exists."),

    ("tc", "TC-05", "Forgot Password — OTP Generation",
     "1. Click 'Forgot Password'.\n2. Enter a registered email address.\n3. Click 'Send OTP'.",
     "A 6-digit OTP is generated and sent to the registered email. Token stored in DB with 15-minute expiration. API returns: 'Password reset code sent.'",
     "OTP email received; 15-minute expiry confirmed in DB.",
     "Pass",
     "Verify OTP is exactly 6 digits (100000–999999). Confirm expiry is datetime.utcnow() + timedelta(minutes=15)."),

    ("tc", "TC-06", "Password Reset with Valid OTP",
     "1. Trigger forgot-password flow.\n2. Use the correct 6-digit OTP and enter a new password.\n3. Submit reset form.",
     "Password is updated. reset_token and reset_token_expiration are cleared in DB. API returns: 'Password updated successfully!'",
     "Password reset; old password no longer valid.",
     "Pass",
     "Verify that the OTP cannot be reused after a successful reset. Old password must fail authentication."),

    ("tc", "TC-07", "Password Reset with Expired OTP",
     "1. Trigger forgot-password flow.\n2. Wait 16 minutes.\n3. Attempt to reset password using the OTP.",
     "System returns HTTP 400: 'Recovery code has expired.' Password remains unchanged.",
     "400 error returned; password unchanged.",
     "Pass",
     "Test boundary condition: OTP exactly at 15-minute mark. Verify DB expiry field is checked against UTC time."),

    ("tc", "TC-08", "Change Password (Authenticated User)",
     "1. Login as a valid user.\n2. Navigate to account settings.\n3. Enter current password and new password.\n4. Submit.",
     "Password is updated. New bcrypt hash stored in DB. Old password immediately invalid. API returns: 'Password updated successfully'.",
     "Password changed; login with old password returns 401.",
     "Pass",
     "Verify current_password is verified via bcrypt.checkpw() before allowing change."),

    ("tc", "TC-09", "Close Account — Full Data Wipe",
     "1. Login as a registered user.\n2. Call DELETE /api/auth/close-account.\n3. Attempt login with the same credentials.",
     "All AnalysisHistory records for the user are deleted. User record is deleted. Subsequent login returns 401.",
     "Account and all history deleted; login fails post-deletion.",
     "Pass",
     "Verify DB rollback occurs if any step in deletion fails. Confirm cascade delete for analysis_history records."),

    # ── 2. SRS Document Analysis — NLP Engine ──────────────────────────────
    ("section", "2. SRS Document Analysis — NLP Engine"),

    ("tc", "TC-10", "Detect Added Requirements (New Text Only)",
     "1. Login.\n2. Submit an analysis request with an empty old_text and a new_text containing 5 requirements.\n3. Observe results.",
     "All 5 requirements appear in the 'added_requirements' list. 'deleted_requirements' and 'modified_requirements' are empty. NLP segmentation via spaCy returns 5 sentences.",
     "5 added requirements returned; deleted and modified lists empty.",
     "Pass",
     "Verify fallback sentence splitting activates if en_core_web_sm is unavailable. Test with both .txt and .docx input."),

    ("tc", "TC-11", "Detect Deleted Requirements (Old Text Only)",
     "1. Login.\n2. Submit analysis with a populated old_text and empty new_text.\n3. Observe results.",
     "All requirements from old_text appear in 'deleted_requirements'. Added and modified lists are empty.",
     "All old requirements classified as deleted.",
     "Pass",
     "Edge case: ensure empty new_text does not cause a division-by-zero in total_reqs calculation. Min value is 1."),

    ("tc", "TC-12", "Detect Modified Requirements (Cosine Similarity 50–99%)",
     "1. Submit old_text with: 'The system must allow users to login.'\n2. Submit new_text with: 'The system must allow users to securely login using 2FA.'\n3. Observe results.",
     "Requirement pair appears in 'modified_requirements' list with a similarity score between 0.50 and 0.99. Old and new text both shown.",
     "Modified pair identified; similarity score returned accurately.",
     "Pass",
     "Verify TF-IDF vectorizer shares a single feature space between old and new requirements. Test cosine_similarity threshold boundary at 0.50."),

    ("tc", "TC-13", "Identical Requirements Are Ignored (Similarity >= 99%)",
     "1. Submit identical old_text and new_text.\n2. Run analysis.",
     "No added, deleted, or modified requirements returned. All requirements classified as unchanged and excluded from results.",
     "Empty lists returned for all three categories.",
     "Pass",
     "Verify SIMILARITY_THRESHOLD_IDENTICAL=0.99. Confirm unchanged requirements are silently filtered, not stored in DB."),

    ("tc", "TC-14", "File Upload Analysis — DOCX Input",
     "1. Login.\n2. POST to /api/analysis/analyze_files with two .docx files (old and new SRS).\n3. Observe results.",
     "Both files are read, text extracted, and the full analysis pipeline executes. Results match those from a direct text API call with same content.",
     "DOCX files parsed; results returned equivalent to text-based analysis.",
     "Pass",
     "Test with both Old_Complex_SRS_v1.docx and New_Complex_SRS_v2.docx from the backend/ sample_docs folder."),

    ("tc", "TC-15", "Analysis Saved to History Database",
     "1. Login and perform a complete SRS analysis.\n2. Immediately call GET /api/history/.\n3. Check the returned list.",
     "The new analysis appears at the top of the history list with correct project_name, created_at timestamp, and risk_score. Full requirement arrays (added, deleted, modified) are stored in the DB.",
     "Analysis record visible in history with accurate metadata.",
     "Pass",
     "Verify JSON columns (added_requirements, deleted_requirements, modified_requirements) are correctly serialised in SQLite."),

    # ── 3. ML Prediction Engine ─────────────────────────────────────────────
    ("section", "3. ML Prediction Engine"),

    ("tc", "TC-16", "Risk Level Prediction — High Risk Scenario",
     "1. Submit analysis with parameters: added=20, deleted=15, modified=10, complexity_score=9.0, team_size=3, sprint_velocity=20.\n2. Observe risk_level in response.",
     "ML RandomForestClassifier predicts risk_level = 'High'. Volatility percentage is above 40%. Affected module is returned.",
     "Risk level 'High' predicted; high volatility confirmed.",
     "Pass",
     "Verify model is loaded from backend/models/ directory. Confirm StandardScaler and OneHotEncoder are applied via sklearn Pipeline."),

    ("tc", "TC-17", "Risk Level Prediction — Low Risk Scenario",
     "1. Submit analysis with minimal changes: added=1, deleted=0, modified=1, complexity_score=2.0, team_size=8, sprint_velocity=60.\n2. Observe ML output.",
     "Risk level returned as 'Low'. Cost increase and time delay predictions are minimal (< 5% cost, < 3 days).",
     "Risk level 'Low' returned; minimal cost and delay predictions.",
     "Pass",
     "Cross-check predicted values against the mathematical formulas in the synthetic dataset generator to verify plausibility."),

    ("tc", "TC-18", "Cost Impact Prediction — High Change Volume",
     "1. Submit analysis with high change volume: added=30, modified=25, complexity_score=8, team_size=4.\n2. Check cost_increase_pct in response.",
     "RandomForestRegressor returns a cost_increase_pct value reflecting significant budget overrun (expected > 25%). Value is a float rounded appropriately.",
     "cost_increase_pct > 25 returned for high-change scenario.",
     "Pass",
     "Verify R² score of cost model is > 0.95 on test split. Model file path: backend/models/cost_model.pkl."),

    ("tc", "TC-19", "Time Delay Prediction — Module-Based Variation",
     "1. Run two analyses with identical change counts but different module values: 'Core Logic' vs 'UI/UX'.\n2. Compare time_delay_days.",
     "Higher complexity module ('Core Logic') produces a longer time_delay_days prediction. Demonstrates module-based OneHotEncoder influence on the regression model.",
     "Core Logic scenario returns higher delay than UI/UX.",
     "Pass",
     "Test all valid module values: Core Logic, UI/UX, Database, API Integration, Testing. Verify no unknown category error from encoder."),

    ("tc", "TC-20", "Affected Module Prediction Returned",
     "1. Submit any valid analysis request.\n2. Check the 'affected_module' field in the API response metrics.",
     "The affected_module field contains a valid string (e.g., 'Core Logic', 'Database'). It is stored in the AnalysisHistory DB record.",
     "Affected module field populated in response and DB.",
     "Pass",
     "Verify that the RandomForestClassifier for affected_module is trained and serialised separately from the risk model."),

    # ── 4. AI Insight Generation ─────────────────────────────────────────────
    ("section", "4. AI Insight Generation"),

    ("tc", "TC-21", "AI Insights Generated for Analysis",
     "1. Run a complete analysis with valid SRS documents.\n2. Check the 'ai_insights' field in the API response.",
     "A non-empty string is returned in ai_insights. The text references the specific risk level, cost increase, time delay, and affected module from the ML output.",
     "AI insights string returned; references ML metrics.",
     "Pass",
     "If OpenAI key is unavailable, verify AIAgent falls back to a template-based insights string rather than raising an exception."),

    ("tc", "TC-22", "AI Insights Stored in Database",
     "1. Perform an analysis.\n2. Retrieve the record via GET /api/history/{id}.\n3. Check ai_insights field.",
     "The full AI-generated insights text is returned in the history detail response. Stored as a TEXT column in SQLite.",
     "ai_insights field populated in history detail response.",
     "Pass",
     "Test with long AI responses (> 2000 characters) to confirm TEXT column has no truncation issues in SQLite."),

    ("tc", "TC-23", "AI Insights Reflect Correct Risk Parameters",
     "1. Submit a High-Risk analysis (large change volume, low team size).\n2. Inspect the ai_insights string for risk-appropriate language.",
     "Insights mention 'high risk', recommend stakeholder review, and reference the specific number of added/deleted/modified requirements passed to AIAgent.generate_insights().",
     "Insights text contextually accurate for high-risk scenario.",
     "Pass",
     "Verify generate_insights() receives: added, deleted, modified counts plus volatility, risk_level, cost_increase, time_delay, affected_module."),

    # ── 5. Analysis History Management ───────────────────────────────────────
    ("section", "5. Analysis History Management"),

    ("tc", "TC-24", "History List — User Isolation",
     "1. Register two separate users (User A and User B).\n2. Each performs one analysis.\n3. Login as User A and call GET /api/history/.",
     "User A sees only their own analysis record. User B's record is not returned. Query is filtered by current_user.id.",
     "Only User A's record returned; User B's hidden.",
     "Pass",
     "Verify filter(AnalysisHistory.user_id == current_user.id) is applied in the ORM query. IDOR protection confirmed."),

    ("tc", "TC-25", "History Detail — Fetch by ID",
     "1. Perform an analysis and note the returned record ID.\n2. Call GET /api/history/{id}.\n3. Inspect response fields.",
     "Full details returned including: project_name, old/new version names, risk_level, volatility, cost_increase_pct, time_delay_days, added/deleted/modified counts and full requirement arrays, ai_insights.",
     "All 12 response fields populated and accurate.",
     "Pass",
     "Test with a record that was created before the JSON columns were added — confirm graceful fallback to empty list []."),

    ("tc", "TC-26", "History Detail — Unauthorised Access (Different User)",
     "1. Login as User A and create an analysis (record ID = X).\n2. Login as User B.\n3. Call GET /api/history/X as User B.",
     "System returns HTTP 404: 'Analysis report not found or unauthorized'. User B cannot access User A's data.",
     "404 returned; IDOR protection enforced.",
     "Pass",
     "Confirm 404 (not 403) is used to prevent confirming existence of the record for a different user."),

    ("tc", "TC-27", "History Pagination — Limit and Skip Parameters",
     "1. Create 10 analysis records for a single user.\n2. Call GET /api/history/?skip=5&limit=3.\n3. Observe returned records.",
     "Exactly 3 records returned, starting from the 6th most recent. Results are ordered by created_at descending.",
     "3 records returned in correct order with skip applied.",
     "Pass",
     "Verify default limit=100 and skip=0 do not cause performance issues on large datasets. Test skip > total records returns empty list."),

    # ── 6. Security & Access Control ─────────────────────────────────────────
    ("section", "6. Security & Access Control"),

    ("tc", "TC-28", "JWT Authentication — Unauthenticated Request Blocked",
     "1. Call POST /api/analysis/ without any Authorization header.\n2. Observe response.",
     "API returns HTTP 401 Unauthorized. No analysis is processed. OAuth2PasswordBearer scheme rejects the request at the FastAPI dependency layer.",
     "401 returned; request rejected before processing.",
     "Pass",
     "Verify all protected routes (analysis, history, change-password, close-account) return 401 without a valid token."),

    ("tc", "TC-29", "JWT Token Expiry — 24-Hour Validation",
     "1. Login and record the issued JWT token.\n2. Simulate token expiry by decoding and modifying the 'exp' claim.\n3. Use the expired token to call a protected endpoint.",
     "API returns HTTP 401: 'Invalid token'. Expired token is not accepted. Access is denied.",
     "401 returned for expired token; access denied.",
     "Pass",
     "Verify SECRET_KEY is loaded from environment variable JWT_SECRET, not hardcoded in production. ALGORITHM must be HS256."),

    ("tc", "TC-30", "Password Hashing — bcrypt Verification",
     "1. Register a user.\n2. Directly query the SQLite DB to inspect the password_hash column.\n3. Attempt to decode the hash.",
     "The stored value is a bcrypt hash (starts with '$2b$'). Plain-text password is not stored anywhere in the database or logs.",
     "bcrypt hash confirmed in DB; plain text absent.",
     "Pass",
     "Verify bcrypt.hashpw() uses gensalt() for unique salts per user. Confirm verify_password() uses bcrypt.checkpw(), not string comparison."),

    ("tc", "TC-31", "IDOR — User Cannot Access Another User's History",
     "1. Login as User A; create an analysis record.\n2. Login as User B; enumerate IDs via GET /api/history/{id} for IDs belonging to User A.",
     "All cross-user requests return 404. The ORM filter (user_id == current_user.id) prevents any data leakage between users.",
     "404 for all cross-user ID requests; no data exposed.",
     "Pass",
     "Test with sequential integer IDs (1, 2, 3...) to simulate ID enumeration attack. Confirm no 200 response for foreign records."),

    # ── 7. Document Parsing & File Handling ──────────────────────────────────
    ("section", "7. Document Parsing & File Handling"),

    ("tc", "TC-32", "Upload Unsupported File Type",
     "1. Login.\n2. POST to /api/analysis/analyze_files with a .jpg image file as old_file.\n3. Observe response.",
     "System returns HTTP 500 with a descriptive error: 'File Analysis failed: [unsupported format]'. No crash or partial result is returned.",
     "500 error returned with descriptive message for unsupported file.",
     "Pass",
     "Verify extract_text_from_file() in documents.py raises a meaningful exception for unsupported extensions. Consider returning 400 instead of 500."),

    ("tc", "TC-33", "Upload Empty Document File",
     "1. Login.\n2. Upload an empty .docx (0-byte or blank content) as the old_file.\n3. Run analysis.",
     "NLP engine handles empty text gracefully. added/deleted/modified lists return empty. No unhandled exception is raised by the server.",
     "Empty lists returned; no server crash.",
     "Pass",
     "Verify nlp_engine.compare_documents() handles empty string for old_text by returning {'added': new_reqs, 'deleted': [], 'modified': []}."),

    ("tc", "TC-34", "Large Document Performance — High Requirement Count",
     "1. Upload two large SRS documents each containing ~200 requirement sentences.\n2. Measure API response time.",
     "Analysis completes within 10 seconds. TF-IDF vectorization and cosine_similarity matrix computation handle 200x200 comparison without timeout.",
     "Response received within 10 seconds; no timeout errors.",
     "Pass",
     "Profile TF-IDF fit_transform() and cosine_similarity() for N=200. Consider caching the vectorizer for repeated module comparisons."),

    # ── 8. Frontend & API Integration ────────────────────────────────────────
    ("section", "8. Frontend & API Integration"),

    ("tc", "TC-35", "Frontend — Analysis Form Submission",
     "1. Open the web application.\n2. Login with valid credentials.\n3. Paste old SRS text and new SRS text into the input fields.\n4. Set project metadata (name, complexity, module, team size, velocity).\n5. Click 'Analyse'.",
     "Frontend POSTs to the backend API. Results panel displays: added/deleted/modified requirement counts, risk level badge, cost increase %, time delay days, affected module, and AI insights text.",
     "Analysis results rendered in UI with all six metric fields.",
     "Pass",
     "Verify JWT token is included in the Authorization: Bearer header for the API call. Test with Vanilla JS fetch() call."),

    ("tc", "TC-36", "Frontend — History Tab Loads Previous Analyses",
     "1. Login and perform at least 2 analyses.\n2. Navigate to the History tab in the dashboard.",
     "History tab fetches GET /api/history/ and renders a table/list showing project name, version comparison, risk score, and date for each record.",
     "History list rendered with correct data for all past analyses.",
     "Pass",
     "Verify that clicking a history record fetches GET /api/history/{id} and displays full detail view including requirement changes."),

    ("tc", "TC-37", "Frontend — Responsive Layout on Mobile Viewport",
     "1. Open the application in a browser.\n2. Resize to a 375px viewport width (mobile).\n3. Navigate through login, analysis, and history tabs.",
     "All pages render without horizontal overflow. Input forms, result panels, and navigation remain usable. No text is truncated or hidden by layout.",
     "All UI elements accessible and visible on 375px viewport.",
     "Pass",
     "Use browser DevTools to simulate iPhone SE resolution. Verify CSS uses flexible units (%, em, rem) not fixed pixel widths."),

    ("tc", "TC-38", "API CORS — Frontend Can Access Backend",
     "1. Open the frontend application served from a different port than the backend.\n2. Perform a login and analysis request.\n3. Inspect browser network tab for CORS errors.",
     "No CORS errors in the browser console. All API calls succeed with HTTP 200/201. Backend returns appropriate Access-Control-Allow-Origin headers.",
     "Zero CORS errors; all API calls succeed cross-origin.",
     "Pass",
     "Verify FastAPI CORS middleware is configured in main.py with appropriate allowed origins. Test with both localhost and 127.0.0.1."),
]

# ═══════════════════════════════════════════════════════════════════════════════
#   BUILD THE WORKBOOK
# ═══════════════════════════════════════════════════════════════════════════════

wb = openpyxl.Workbook()
ws = wb.active
ws.title = "Sprint 2 Test Cases"

# ── Column Widths (mirror the sample: A=8, B=28, C=48, D=38, E=28, F=10, G=36)
COL_WIDTHS = [8, 28, 48, 38, 28, 10, 36]
for i, w in enumerate(COL_WIDTHS, start=1):
    ws.column_dimensions[get_column_letter(i)].width = w

# ── Row 1: Title (merged A1:G1, height=30) ─────────────────────────────────
ws.merge_cells("A1:G1")
style_title(ws["A1"], TITLE)
ws.row_dimensions[1].height = 30

# ── Row 2: Column Headers (height=36) ──────────────────────────────────────
ws.row_dimensions[2].height = 36
for col_idx, header in enumerate(HEADERS, start=1):
    style_col_header(ws.cell(row=2, column=col_idx), header)

# ── Data Rows ───────────────────────────────────────────────────────────────
current_row = 3
tc_index    = 0   # alternating index for data rows

for item in ROWS:
    if item[0] == "section":
        _, section_title = item
        ws.merge_cells(f"A{current_row}:G{current_row}")
        style_section(ws.cell(row=current_row, column=1), section_title)
        # Style the merged-away cells too (to avoid default white bg bleed)
        for col in range(2, 8):
            c = ws.cell(row=current_row, column=col)
            c.fill  = PatternFill("solid", fgColor=SECTION_TEAL)
            c.border = thin_border()
        ws.row_dimensions[current_row].height = 18
        current_row += 1

    elif item[0] == "tc":
        _, tc_id, title, steps, expected, actual, status, notes = item
        is_alt = (tc_index % 2 == 1)
        tc_index += 1

        row_data = [tc_id, title, steps, expected, actual, status, notes]
        for col_idx, value in enumerate(row_data, start=1):
            cell = ws.cell(row=current_row, column=col_idx)
            is_pass_cell = (col_idx == 6 and status == "Pass")
            style_data_cell(cell, value, is_alt=is_alt, is_pass=is_pass_cell)
            if is_pass_cell:
                # Override font color for Pass status
                cell.font = Font(name="Arial", size=9, bold=True, color="FF1E8449")
                cell.alignment = Alignment(horizontal="center", vertical="top", wrap_text=True)

        ws.row_dimensions[current_row].height = 80
        current_row += 1

# ── Freeze panes (freeze rows 1 and 2) ─────────────────────────────────────
ws.freeze_panes = "A3"

# ── Auto-filter on header row ───────────────────────────────────────────────
ws.auto_filter.ref = f"A2:G{current_row - 1}"

# ── Save ────────────────────────────────────────────────────────────────────
output_path = r"C:\Users\vasau\OneDrive\Desktop\REQUIREMENT_CHANGE_PRD\Sprint2_TestCases_SRS_System.xlsx"
wb.save(output_path)
print(f"[OK] File saved to: {output_path}")
print(f"[OK] Total test cases: {tc_index}")
print(f"[OK] Total rows used: {current_row - 1}")
