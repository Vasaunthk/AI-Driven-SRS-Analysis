// AI Requirements Change Analysis V6 — No-Login Frontend
// Backend API: http://localhost:8000/api
const API_BASE = 'http://localhost:8000/api';

// ─── Global state ───────────────────────────────────────
let globalResults = null;
let allHistoryData = [];

// ─── Scroll to section helper ────────────────────────────
function scrollToSection(sectionId) {
    document.querySelectorAll('.page-section').forEach(sec => {
        sec.style.display = 'none';
    });
    const el = document.getElementById(sectionId);
    if (el) {
        el.style.display = 'block';
        if (sectionId === 'profile-section') {
            try { renderProfileData(); } catch (e) { console.error("Profile render error:", e); }
        }
        window.scrollTo(0, 0); // Jump to top of the page cleanly
        // Update sidebar highlight
        updateSidebarActive(sectionId.replace('-section', ''));
    }
}

// ─── Update sidebar active state ─────────────────────────
function updateSidebarActive(target) {
    document.querySelectorAll('.nav-item').forEach(item => {
        item.classList.remove('active');
        if (item.getAttribute('data-target') === target) {
            item.classList.add('active');
        }
    });
    // Update breadcrumb
    const labels = {
        dashboard: '🏘 Dashboard',
        upload: '📤 Upload & Analyze',
        results: '📊 Analysis Results',
        history: '🕒 Analysis History',
        reports: '📄 Download Reports'
    };
    const bread = document.getElementById('currentBread');
    if (bread && labels[target]) bread.textContent = labels[target];
}

// ─── File name display ────────────────────────────────────
function updateFileName(inputId, displayId) {
    const input = document.getElementById(inputId);
    const display = document.getElementById(displayId);
    if (input && input.files[0]) {
        display.textContent = '📎 ' + input.files[0].name;
    }
}

// ─── Tab switching (results view) ────────────────────────
function switchTab(el) {
    document.querySelectorAll('.tab').forEach(t => t.classList.remove('active'));
    el.classList.add('active');
    const type = el.getAttribute('data-tab');
    if (globalResults) renderChanges(type);
}

// ─── Backend health check ────────────────────────────────
async function checkBackendStatus() {
    const dot = document.getElementById('statusDot');
    const txt = document.getElementById('statusText');
    try {
        const res = await fetch('http://localhost:8000/', { signal: AbortSignal.timeout(3000) });
        if (res.ok) {
            dot.className = 'status-dot online';
            txt.textContent = 'API Connected';
        } else throw new Error();
    } catch {
        dot.className = 'status-dot offline';
        txt.textContent = 'API Offline';
    }
}

// ─── Upload & Analysis ───────────────────────────────────
async function handleUpload(e) {
    e.preventDefault();

    const oldFile = document.getElementById('oldDoc').files[0];
    const newFile = document.getElementById('newDoc').files[0];
    const projectName = document.getElementById('projectName').value.trim();

    if (!oldFile || !newFile) {
        alert('⚠️ Please select both the Previous and Current SRS documents.');
        return;
    }
    if (!projectName) {
        alert('⚠️ Please enter a Project Name.');
        return;
    }

    const analyzeBtn = document.getElementById('analyzeBtn');
    const loader = document.getElementById('loadingIndicator');
    analyzeBtn.disabled = true;
    analyzeBtn.textContent = '⏳ Analyzing...';
    loader.classList.remove('hidden');

    scrollToSection('upload-section');

    const formData = new FormData();
    formData.append('project_name', projectName);
    formData.append('module', document.getElementById('moduleName').value);
    formData.append('complexity_score', document.getElementById('complexity').value);
    formData.append('team_size', document.getElementById('teamSize').value);
    formData.append('sprint_velocity', document.getElementById('sprintVelocity').value);
    formData.append('old_file', oldFile);
    formData.append('new_file', newFile);

    try {
        const response = await authedFetch(`${API_BASE}/analysis/analyze_files`, {
            method: 'POST',
            body: formData
        });

        if (!response.ok) {
            const errData = await response.json().catch(() => ({}));
            throw new Error(errData.detail || `Server error ${response.status}`);
        }

        const data = await response.json();
        globalResults = data;

        populateResults(data);
        setTimeout(() => scrollToSection('results-section'), 300);

        fetchHistory();
        fetchReports();
        loadDashboardStats();

    } catch (error) {
        alert('❌ Analysis failed:\n' + error.message);
        console.error(error);
    } finally {
        analyzeBtn.disabled = false;
        analyzeBtn.textContent = '🔍 Analyze Changes';
        loader.classList.add('hidden');
    }
}

// ─── Populate Results Section ────────────────────────────
function populateResults(data) {
    const placeholder = document.getElementById('noResultsPlaceholder');
    const content = document.getElementById('resultsContent');

    placeholder.classList.add('hidden');
    content.classList.remove('hidden');

    document.getElementById('aiInsightText').textContent = data.ai_insights || 'No insights available.';

    const m = data.metrics;
    const riskEl = document.getElementById('riskValue');
    riskEl.textContent = m.risk_level;
    riskEl.style.color = m.risk_level === 'High' ? 'var(--danger)' :
                         m.risk_level === 'Medium' ? 'var(--warning)' : 'var(--success)';

    document.getElementById('volatilityValue').textContent = (m.volatility || 0).toFixed(1) + '%';
    document.getElementById('delayValue').textContent = (m.time_delay_days || 0).toFixed(1) + ' days';
    document.getElementById('costValue').textContent = '+' + (m.cost_increase_pct || 0).toFixed(2) + '%';

    document.getElementById('addedCount').textContent = data.added_requirements.length;
    document.getElementById('deletedCount').textContent = data.deleted_requirements.length;
    document.getElementById('modifiedCount').textContent = data.modified_requirements.length;

    document.querySelectorAll('.tab').forEach(t => t.classList.remove('active'));
    const firstTab = document.querySelector('.tab[data-tab="added"]');
    if (firstTab) firstTab.classList.add('active');

    renderChanges('added');
}

// ─── Render change items ──────────────────────────────────
function renderChanges(type) {
    const box = document.getElementById('changesBox');
    if (!box || !globalResults) return;
    box.innerHTML = '';

    if (type === 'added') {
        const items = globalResults.added_requirements;
        if (!items.length) {
            box.innerHTML = '<p class="text-muted py-4 text-center">No added requirements detected.</p>';
            return;
        }
        items.forEach(req => {
            box.innerHTML += `<div class="req-item added">✅ ${escHtml(req)}</div>`;
        });

    } else if (type === 'deleted') {
        const items = globalResults.deleted_requirements;
        if (!items.length) {
            box.innerHTML = '<p class="text-muted py-4 text-center">No deleted requirements detected.</p>';
            return;
        }
        items.forEach(req => {
            box.innerHTML += `<div class="req-item deleted">🗑 ${escHtml(req)}</div>`;
        });

    } else if (type === 'modified') {
        const items = globalResults.modified_requirements;
        if (!items.length) {
            box.innerHTML = '<p class="text-muted py-4 text-center">No modified requirements detected.</p>';
            return;
        }
        items.forEach(mod => {
            box.innerHTML += `
                <div class="req-item modified">
                    <div class="mod-old">− ${escHtml(mod.old || '')}</div>
                    <div class="mod-new">+ ${escHtml(mod.new || '')}</div>
                    <div class="similarity-badge">${((mod.similarity || 0) * 100).toFixed(1)}% similar</div>
                </div>`;
        });
    }
}

// ─── History ─────────────────────────────────────────────
async function fetchHistory() {
    const tbody = document.getElementById('historyTableBody');
    try {
        const res = await authedFetch(`${API_BASE}/history/`);
        if (!res.ok) return;
        const data = await res.json();
        allHistoryData = data;

        if (!data.length) {
            tbody.innerHTML = '<tr><td colspan="6" class="text-center text-muted py-4">No analysis history found.</td></tr>';
            return;
        }

        tbody.innerHTML = '';
        data.forEach((item, idx) => {
            const dateStr = new Date(item.created_at).toLocaleDateString();
            const riskClass = item.risk_score === 'High' ? 'status-high' :
                              item.risk_score === 'Medium' ? 'status-medium' : 'status-low';
            const tr = document.createElement('tr');
            tr.innerHTML = `
                <td>${idx + 1}</td>
                <td><strong>${escHtml(item.project_name)}</strong></td>
                <td>${dateStr}</td>
                <td><span class="version-text">${escHtml(item.versions_compared)}</span></td>
                <td><span class="status-badge ${riskClass}">${item.risk_score}</span></td>
                <td>
                    <button class="btn-icon" onclick="viewResult(${item.id})" title="View Results">👁 View</button>
                    <button class="btn-icon btn-icon-pdf" onclick="downloadReportById(${item.id})" title="Download PDF">📥 PDF</button>
                </td>`;
            tbody.appendChild(tr);
        });
    } catch (err) {
        console.error(err);
        tbody.innerHTML = '<tr><td colspan="6" class="text-center text-danger py-4">⚠️ Failed to load history. Is the backend running?</td></tr>';
    }
}

// ─── View a past history item in Results section ─────────
async function viewResult(id) {
    scrollToSection('results-section');
    document.getElementById('noResultsPlaceholder').classList.add('hidden');
    document.getElementById('resultsContent').classList.remove('hidden');

    try {
        const res = await authedFetch(`${API_BASE}/history/${id}`);
        if(!res.ok) throw new Error("Failed to load");
        const data = await res.json();

        globalResults = {
            ai_insights: data.ai_insights,
            added_requirements: data.added_requirements || [],
            deleted_requirements: data.deleted_requirements || [],
            modified_requirements: data.modified_requirements || [],
            metrics: {
                risk_level: data.risk_level || data.risk_score,
                volatility: data.volatility,
                time_delay_days: data.time_delay_days,
                cost_increase_pct: data.cost_increase_pct
            }
        };

        populateResults(globalResults);
    } catch (err) {
        alert('❌ Could not load this analysis: ' + err.message);
    }
}

// ─── Fetch Reports ────────────────────────────────
async function fetchReports() {
    const container = document.getElementById('reportsListContainer');
    try {
        const res = await authedFetch(`${API_BASE}/history/`);
        if (!res.ok) throw new Error('Failed');
        const data = await res.json();

        if (!data.length) {
            container.innerHTML = '<p class="text-center text-muted py-4">No reports available. Run an analysis first.</p>';
            return;
        }

        container.innerHTML = '';
        data.forEach(item => {
            const dateStr = new Date(item.created_at).toLocaleDateString();
            const riskClass = item.risk_score === 'High' ? 'status-high' :
                              item.risk_score === 'Medium' ? 'status-medium' : 'status-low';
            const div = document.createElement('div');
            div.className = 'report-item';
            div.innerHTML = `
                <div class="report-info">
                    <h3>${escHtml(item.project_name)} — Analysis Report</h3>
                    <div class="report-meta">
                        <span>📅 ${dateStr}</span>
                        <span>Versions: ${escHtml(item.versions_compared)}</span>
                        <span class="status-badge ${riskClass}">${item.risk_score} Risk</span>
                    </div>
                </div>
                <div class="report-actions">
                    <button class="btn-outline btn-sm" onclick="viewResult(${item.id})">👁 View</button>
                    <button class="btn-primary btn-sm" onclick="downloadReportById(${item.id})">📥 Download PDF</button>
                </div>`;
            container.appendChild(div);
        });
    } catch (err) {
        container.innerHTML = '<p class="text-center text-danger py-4">⚠️ Failed to load reports.</p>';
    }
}

// ─── Dashboard Stats ──────────────────────────────────────
async function loadDashboardStats() {
    try {
        const res = await authedFetch(`${API_BASE}/history/`);
        if (!res.ok) return;
        const data = await res.json();
        allHistoryData = data;

        document.getElementById('totalAnalyses').textContent = data.length;
        document.getElementById('highRiskCount').textContent = data.filter(d => d.risk_score === 'High').length;
        document.getElementById('lowRiskCount').textContent = data.filter(d => d.risk_score === 'Low').length;

        const list = document.getElementById('recentActivityList');
        if (!data.length) {
            list.innerHTML = '<p class="text-center text-muted py-4">No analyses yet. Upload documents to get started.</p>';
            return;
        }

        list.innerHTML = '';
        const recent = data.slice(0, 5);
        recent.forEach(item => {
            const dateStr = new Date(item.created_at).toLocaleDateString();
            const riskClass = item.risk_score === 'High' ? 'status-high' :
                              item.risk_score === 'Medium' ? 'status-medium' : 'status-low';
            const div = document.createElement('div');
            div.className = 'activity-item';
            div.innerHTML = `
                <span class="activity-name">📁 ${escHtml(item.project_name)}</span>
                <span class="status-badge ${riskClass}">${item.risk_score}</span>
                <span class="activity-date">${dateStr}</span>
                <span class="activity-action" onclick="viewResult(${item.id})">👁 View</span>`;
            list.appendChild(div);
        });

    } catch {
        document.getElementById('totalAnalyses').textContent = 'N/A';
        document.getElementById('highRiskCount').textContent = 'N/A';
        document.getElementById('lowRiskCount').textContent = 'N/A';
        document.getElementById('recentActivityList').innerHTML =
            '<p class="text-center text-danger py-4">⚠️ Could not reach backend API at http://localhost:8000</p>';
    }
}

// ─── PDF EXPORT ──────────────────────────────────
async function downloadReportById(id) {
    try {
        const res = await authedFetch(`${API_BASE}/history/${id}`);
        if (!res.ok) {
            alert('Failed to fetch data for report generation.');
            return;
        }
        const d = await res.json();
        
        const printWindow = window.open('', '_blank');
        if (!printWindow) {
            alert("❌ Popup blocked! Please allow popups to generate the PDF Report.");
            return;
        }

        const rawHtml = buildPdfTemplate(d);
        
        printWindow.document.write(`
            <!DOCTYPE html>
            <html>
            <head>
                <title>${(d.project_name || 'Analysis_Report').replace(/\s+/g, '_')}</title>
                <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">
                <style>
                    body { margin: 0; display: flex; justify-content: center; -webkit-print-color-adjust: exact !important; print-color-adjust: exact !important; background: white; }
                    @page { size: letter portrait; margin: 0.5in; }
                </style>
            </head>
            <body>
                ${rawHtml}
                <script>window.onload = () => { setTimeout(() => { window.print(); }, 400); };</script>
            </body>
            </html>
        `);
        printWindow.document.close();

    } catch (err) {
        alert('❌ PDF generation failed: ' + err.message);
        console.error(err);
    }
}

function buildPdfTemplate(d) {
    const riskVal = d.risk_level || d.risk_score || 'Unknown';
    const riskColor = riskVal === 'High' ? '#e74c3c' : riskVal === 'Medium' ? '#f1c40f' : '#2eca71';
    
    // Calculate percentages for the stacked bar
    const total = (d.added_count || 0) + (d.deleted_count || 0) + (d.modified_count || 0) || 1;
    const addedPct = ((d.added_count || 0) / total * 100).toFixed(1);
    const deletedPct = ((d.deleted_count || 0) / total * 100).toFixed(1);
    const modifiedPct = ((d.modified_count || 0) / total * 100).toFixed(1);

    // Advanced Extraction: Affected Modules
    let moduleHTML = '';
    try {
        let modules = typeof d.affected_modules === 'string' ? JSON.parse(d.affected_modules.replace(/'/g, '"')) : d.affected_modules;
        if (Array.isArray(modules) && modules.length > 0) {
            moduleHTML = modules.map(m => `<span style="display:inline-block;background:#eef2fa;color:#3354ff;font-size:12px;font-weight:700;padding:6px 12px;border-radius:15px;margin:4px 6px 4px 0;border:1px solid #d4def1;">${escHtml(m)}</span>`).join('');
        } else if (modules) {
            moduleHTML = `<span style="color:#2b3b55;font-size:13px;font-weight:600">${escHtml(String(modules))}</span>`;
        }
    } catch(e) { 
        moduleHTML = `<span style="color:#2b3b55;font-size:13px;font-weight:600">${escHtml(d.affected_modules || 'None detected')}</span>`;
    }
    
    if(!moduleHTML) moduleHTML = '<span style="color:#a0aabf;font-style:italic">No explicit modules impacted</span>';

    // Advanced Extraction: Detailed Requirement Arrays
    let addedRows = '';
    if (d.added_requirements && d.added_requirements.length > 0) {
        addedRows = `
        <h3 style="font-size:15px;color:#27ae60;margin-top:35px;border-bottom:2px solid #eaedf3;padding-bottom:8px;font-weight:800;letter-spacing:0.5px">■ Newly Added Requirements</h3>
        <ul style="padding-left:20px;font-size:12.5px;color:#2b3b55;line-height:1.7;page-break-inside:auto;margin-top:12px">
            ${d.added_requirements.map(req => `<li style="margin-bottom:10px;page-break-inside:avoid;background:#f9fcfb;padding:8px;border-radius:6px;border-left:3px solid #2eca71"><span style="color:#2eca71;font-weight:900;margin-right:6px">+</span> ${escHtml(typeof req === 'object' ? req.text || JSON.stringify(req) : req)}</li>`).join('')}
        </ul>
        `;
    }

    let deletedRows = '';
    if (d.deleted_requirements && d.deleted_requirements.length > 0) {
        deletedRows = `
        <h3 style="font-size:15px;color:#c0392b;margin-top:35px;border-bottom:2px solid #eaedf3;padding-bottom:8px;font-weight:800;letter-spacing:0.5px">■ Deleted Requirements</h3>
        <ul style="padding-left:20px;font-size:12.5px;color:#555;line-height:1.7;page-break-inside:auto;margin-top:12px">
            ${d.deleted_requirements.map(req => `<li style="margin-bottom:10px;page-break-inside:avoid;text-decoration:line-through;background:#fff5f5;padding:8px;border-radius:6px;border-left:3px solid #e74c3c"><span style="color:#e74c3c;font-weight:900;margin-right:6px">-</span> ${escHtml(typeof req === 'object' ? req.text || JSON.stringify(req) : req)}</li>`).join('')}
        </ul>
        `;
    }

    let modifiedRows = '';
    if (d.modified_requirements && d.modified_requirements.length > 0) {
        modifiedRows = `
        <h3 style="font-size:15px;color:#d68a18;margin-top:35px;border-bottom:2px solid #eaedf3;padding-bottom:8px;font-weight:800;letter-spacing:0.5px">■ Modified Requirements (Before & After)</h3>
        <table style="width:100%;font-size:12px;border-collapse:collapse;margin-top:12px;page-break-inside:auto;box-shadow:0 2px 10px rgba(0,0,0,0.02)">
            <thead>
                <tr>
                    <th style="background:#fdf9f1;color:#d68a18;padding:10px;text-align:left;border:1px solid #eaedf3;width:50%;text-transform:uppercase;font-size:10px;letter-spacing:1px">Original Version</th>
                    <th style="background:#f4f6ff;color:#3354ff;padding:10px;text-align:left;border:1px solid #eaedf3;width:50%;text-transform:uppercase;font-size:10px;letter-spacing:1px">Updated Version</th>
                </tr>
            </thead>
            <tbody>
                ${d.modified_requirements.map(req => {
                    let oldTxt = "—"; let newTxt = "—";
                    if (typeof req === 'object') {
                        oldTxt = req.old || "—";
                        newTxt = req.new || "—";
                    } else {
                        newTxt = req;
                    }
                    return `<tr style="page-break-inside:avoid;">
                        <td style="padding:14px;border:1px solid #eaedf3;color:#7987a1;background:#fafbfc;vertical-align:top;line-height:1.6">${escHtml(oldTxt)}</td>
                        <td style="padding:14px;border:1px solid #eaedf3;color:#2b3b55;background:#ffffff;vertical-align:top;line-height:1.6;font-weight:500">${escHtml(newTxt)}</td>
                    </tr>`;
                }).join('')}
            </tbody>
        </table>
        `;
    }

    return `
    <div style="font-family:'Inter',sans-serif;padding:30px;color:#2b3b55;width:800px;margin:0 auto;background:#fff;">
        
        <!-- Header -->
        <div style="text-align:center;margin-bottom:30px;border-bottom:3px solid #3354ff;padding-bottom:20px;">
            <h1 style="color:#3354ff;font-size:28px;font-weight:800;margin:0;letter-spacing:-0.5px">AI Requirements Analysis</h1>
            <p style="color:#7987a1;margin-top:8px;font-size:13px;font-weight:500">Generated by AI Change Analysis V6 · ${new Date().toLocaleString()}</p>
        </div>
        
        <!-- Project Context -->
        <div style="background:linear-gradient(135deg, #f4f6ff 0%, #f9f4ff 100%);padding:22px;border-radius:12px;margin-bottom:24px;border:1px solid #eaedf3">
            <h2 style="font-size:15px;color:#3354ff;margin-top:0;margin-bottom:12px;text-transform:uppercase;letter-spacing:0.5px">Project Overview</h2>
            <table style="width:100%;font-size:14px;border-collapse:collapse">
                <tr><td style="padding:6px 0;color:#7987a1;font-weight:600;width:150px">Project Name</td><td style="font-weight:700;color:#2b3b55">${escHtml(d.project_name)}</td></tr>
                <tr><td style="padding:6px 0;color:#7987a1;font-weight:600">Analysis Date</td><td style="font-weight:600;color:#2b3b55">${new Date(d.created_at).toLocaleString()}</td></tr>
                <tr><td style="padding:6px 0;color:#7987a1;font-weight:600">Versions Compared</td><td style="font-weight:600;color:#2b3b55">${escHtml(d.old_version_name || '—')} → ${escHtml(d.new_version_name || '—')}</td></tr>
            </table>
        </div>
        
        <!-- Executive Metrics Grid -->
        <h2 style="font-size:15px;color:#3354ff;margin-bottom:12px;text-transform:uppercase;letter-spacing:0.5px">Impact Predictions</h2>
        <div style="display:flex;gap:12px;margin-bottom:25px;">
            <div style="flex:1;background:#fff;padding:16px;border:1px solid #eaedf3;border-radius:10px;text-align:center;">
                <div style="font-size:11px;color:#7987a1;font-weight:700;text-transform:uppercase;letter-spacing:0.5px">Risk Level</div>
                <div style="margin-top:8px;font-size:22px;font-weight:800;color:${riskColor};">${riskVal}</div>
                <!-- Risk Meter Bar -->
                <div style="height:6px;width:100%;background:#eee;border-radius:3px;margin-top:10px;position:relative;overflow:hidden">
                    <div style="height:100%;border-radius:3px;background:${riskColor};width:${riskVal === 'High' ? '92%' : (riskVal === 'Medium' ? '50%' : '15%')}"></div>
                </div>
            </div>
            <div style="flex:1;background:#fff;padding:16px;border:1px solid #eaedf3;border-radius:10px;text-align:center;">
                <div style="font-size:11px;color:#7987a1;font-weight:700;text-transform:uppercase;letter-spacing:0.5px">System Volatility</div>
                <div style="font-size:22px;font-weight:800;color:#2b3b55;margin-top:8px">${(d.volatility || 0).toFixed(1)}%</div>
                <div style="font-size:10px;color:#a0aabf;margin-top:8px;font-weight:600;text-transform:uppercase">Codebase Iteration</div>
            </div>
            <div style="flex:1;background:#fff;padding:16px;border:1px solid #eaedf3;border-radius:10px;text-align:center;">
                <div style="font-size:11px;color:#7987a1;font-weight:700;text-transform:uppercase;letter-spacing:0.5px">Time Delay</div>
                <div style="font-size:22px;font-weight:800;color:#2b3b55;margin-top:8px">${(d.time_delay_days || 0).toFixed(0)} Days</div>
                <div style="font-size:10px;color:#a0aabf;margin-top:8px;font-weight:600;text-transform:uppercase">Sprint Pushback</div>
            </div>
            <div style="flex:1;background:#fff;padding:16px;border:1px solid #eaedf3;border-radius:10px;text-align:center;">
                <div style="font-size:11px;color:#7987a1;font-weight:700;text-transform:uppercase;letter-spacing:0.5px">Cost Impact</div>
                <div style="font-size:22px;font-weight:800;color:#e74c3c;margin-top:8px">+${(d.cost_increase_pct || 0).toFixed(1)}%</div>
                <div style="font-size:10px;color:#a0aabf;margin-top:8px;font-weight:600;text-transform:uppercase">Budget Increase</div>
            </div>
        </div>
        
        <!-- Requirement Changes Visualization -->
        <h2 style="font-size:15px;color:#3354ff;margin-bottom:12px;text-transform:uppercase;letter-spacing:0.5px">Requirement Modifications</h2>
        <div style="background:#fff;border:1px solid #eaedf3;padding:20px;border-radius:10px;margin-bottom:25px;">
            <div style="display:flex;justify-content:space-between;margin-bottom:14px;font-weight:700;font-size:14px">
                <span style="color:#2eca71"><span style="font-size:16px;vertical-align:bottom">■</span> Added: ${d.added_count}</span>
                <span style="color:#f1c40f"><span style="font-size:16px;vertical-align:bottom">■</span> Modified: ${d.modified_count}</span>
                <span style="color:#e74c3c"><span style="font-size:16px;vertical-align:bottom">■</span> Deleted: ${d.deleted_count}</span>
            </div>
            
            <!-- Stacked Bar Chart -->
            <div style="display:flex;height:24px;width:100%;background:#eaedf3;border-radius:4px;overflow:hidden;box-shadow:inset 0 1px 2px rgba(0,0,0,0.06)">
                <div style="width:${addedPct}%; background:linear-gradient(90deg,#27ae60,#2eca71); display:flex;align-items:center;justify-content:center;color:#fff;font-size:10px;font-weight:800">${addedPct > 4 ? addedPct+'%' : ''}</div>
                <div style="width:${modifiedPct}%; background:linear-gradient(90deg,#f39c12,#f1c40f); display:flex;align-items:center;justify-content:center;color:#fff;font-size:10px;font-weight:800">${modifiedPct > 4 ? modifiedPct+'%' : ''}</div>
                <div style="width:${deletedPct}%; background:linear-gradient(90deg,#c0392b,#e74c3c); display:flex;align-items:center;justify-content:center;color:#fff;font-size:10px;font-weight:800">${deletedPct > 4 ? deletedPct+'%' : ''}</div>
            </div>
        </div>

        <!-- AI Insights -->
        <h2 style="font-size:15px;color:#3354ff;margin-bottom:12px;text-transform:uppercase;letter-spacing:0.5px">AI Strategic Recommendations</h2>
        <div style="background:#f9f4ff;padding:20px;border-left:5px solid #9024f5;border-radius:0 8px 8px 0;margin-bottom:30px;">
            <p style="font-style:italic;color:#444;line-height:1.7;font-size:14px;margin:0;">
                <span style="font-size:20px;color:#9024f5;font-weight:bold;margin-right:6px">❝</span>
                ${escHtml(d.ai_insights || 'No insights available.')}
            </p>
        </div>
        
        <!-- Component Risk Modules -->
        <h2 style="font-size:15px;color:#3354ff;margin-bottom:12px;text-transform:uppercase;letter-spacing:0.5px">Impacted Technical Modules</h2>
        <div style="background:#ffffff;padding:2px;margin-bottom:40px;">
            ${moduleHTML}
        </div>

        <!-- Comprehensive Data Breakdown -->
        <div style="page-break-before:auto;">
            ${addedRows}
            ${deletedRows}
            ${modifiedRows}
        </div>
        
        <!-- Footer -->
        <div style="margin-top:50px;text-align:center;font-size:11px;color:#b0b8cf;border-top:1px solid #eaedf3;padding-top:20px;font-weight:600;letter-spacing:0.5px">
            AI Requirements Change Analysis System V6 · Confidential Document
        </div>
    </div>`;
}

// ─── AUTHENTICATION & UI ROUTING ────────────────────────────────────────────

let currentAuthMode = 'login'; // 'login', 'signup', 'forgot', 'reset'

function checkAuthState() {
    const token = localStorage.getItem('token');
    if (token) {
        document.getElementById('landing-view').classList.add('hidden');
        document.getElementById('auth-modal').classList.add('hidden');
        document.getElementById('app-container').classList.remove('hidden');
        scrollToSection('dashboard-section');
    } else {
        document.getElementById('landing-view').classList.remove('hidden');
        document.getElementById('app-container').classList.add('hidden');
    }
}

function showDemo() {
    document.getElementById('landing-hero').classList.add('hidden');
    document.getElementById('demo-flow').classList.remove('hidden');
    nextSlide(1);
}

function closeDemo() {
    document.getElementById('demo-flow').classList.add('hidden');
    document.getElementById('landing-hero').classList.remove('hidden');
}

function nextSlide(step) {
    document.querySelectorAll('.demo-slide').forEach(el => el.classList.add('hidden'));
    document.getElementById(`slide${step}`).classList.remove('hidden');
    
    document.querySelectorAll('.demo-stepper .step').forEach((el, index) => {
        el.classList.remove('active');
        if(index < step) el.classList.add('active');
    });
}

function openAuth(mode) {
    document.getElementById('auth-modal').classList.remove('hidden');
    currentAuthMode = mode;
    updateAuthUI();
}

function closeAuth() {
    document.getElementById('auth-modal').classList.add('hidden');
}

function toggleAuthMode() {
    if (currentAuthMode === 'login' || currentAuthMode === 'forgot' || currentAuthMode === 'reset') {
        currentAuthMode = 'signup';
    } else {
        currentAuthMode = 'login';
    }
    updateAuthUI();
}

function showForgotPassword() {
    currentAuthMode = 'forgot';
    updateAuthUI();
}

function updateAuthUI() {
    const title = document.getElementById('auth-title');
    const sub = document.getElementById('auth-subtitle');
    const pwdGroup = document.getElementById('pwd-group');
    const pwdResetGroup = document.getElementById('pwd-reset-group');
    const pwdNewGroup = document.getElementById('pwd-new-group');
    
    const mainActs = document.getElementById('main-actions');
    const mainBtn = document.getElementById('btn-main-action');
    const forgotActs = document.getElementById('forgot-actions');
    const resetActs = document.getElementById('reset-actions');
    const footer = document.getElementById('auth-footer');

    // Reset visibility
    pwdGroup.classList.remove('hidden');
    pwdResetGroup.classList.add('hidden');
    pwdNewGroup.classList.add('hidden');
    mainActs.classList.add('hidden');
    forgotActs.classList.add('hidden');
    resetActs.classList.add('hidden');
    footer.classList.remove('hidden');
    
    document.getElementById('auth-error').classList.add('hidden');
    document.getElementById('auth-success').classList.add('hidden');

    if (currentAuthMode === 'login') {
        title.textContent = 'Welcome Back';
        sub.textContent = 'Sign in to your account to continue';
        mainActs.classList.remove('hidden');
        if (mainBtn) mainBtn.textContent = 'Login';
        footer.innerHTML = `<a href="#" onclick="toggleAuthMode()">Don't have an account? Sign Up</a><br><a href="#" onclick="showForgotPassword()" style="margin-top:8px;display:inline-block">Forgot Password?</a>`;
    } 
    else if (currentAuthMode === 'signup') {
        title.textContent = 'Create Account';
        sub.textContent = 'Join the platform to analyze requirements';
        mainActs.classList.remove('hidden');
        if (mainBtn) mainBtn.textContent = 'Sign Up';
        footer.innerHTML = `<a href="#" onclick="toggleAuthMode()">Already have an account? Login</a>`;
    }
    else if (currentAuthMode === 'forgot') {
        title.textContent = 'Reset Password';
        sub.textContent = 'Enter your email to receive a recovery code';
        pwdGroup.classList.add('hidden');
        forgotActs.classList.remove('hidden');
        footer.innerHTML = `<a href="#" onclick="toggleAuthMode()">Back to Login</a>`;
    }
    else if (currentAuthMode === 'reset') {
        title.textContent = 'Enter Code';
        sub.textContent = 'Check your email for the 6-digit recovery code';
        pwdGroup.classList.add('hidden');
        pwdResetGroup.classList.remove('hidden');
        pwdNewGroup.classList.remove('hidden');
        resetActs.classList.remove('hidden');
        footer.innerHTML = `<a href="#" onclick="toggleAuthMode()">Back to Login</a>`;
    }
}

async function submitAuth(e, actionOverride) {
    if (e) e.preventDefault();
    
    const action = actionOverride || currentAuthMode;
    
    const email = document.getElementById('auth-email').value;
    const password = document.getElementById('auth-password').value;
    const resetCode = document.getElementById('auth-reset-code').value;
    const newPassword = document.getElementById('auth-newpassword').value;
    
    const errorEl = document.getElementById('auth-error');
    const successEl = document.getElementById('auth-success');
    errorEl.classList.add('hidden');
    successEl.classList.add('hidden');

    if (!email) { errorEl.textContent = "Email is required."; errorEl.classList.remove('hidden'); return; }

    try {
        let res, data;
        if (action === 'login' || action === 'signup') {
            if (!password) { errorEl.textContent = "Password is required."; errorEl.classList.remove('hidden'); return; }
            res = await fetch(`${API_BASE}/auth/${action}`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ email, password })
            });
            data = await res.json();
            
            if (res.ok) {
                localStorage.setItem('token', data.token);
                localStorage.setItem('userEmail', data.email || email); // Save email for profile
                checkAuthState();
                
                // Immediately refresh context for the new account
                loadDashboardStats();
                fetchHistory();
                fetchReports();
                
            } else {
                throw new Error(data.detail || "Authentication failed");
            }
        } 
        else if (action === 'send-reset') {
            res = await fetch(`${API_BASE}/auth/forgot-password`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ email })
            });
            data = await res.json();
            if (res.ok) {
                currentAuthMode = 'reset';
                updateAuthUI();
                successEl.textContent = "Reset code dispatched to email!";
                successEl.classList.remove('hidden');
            } else { throw new Error(data.detail); }
        }
        else if (action === 'finalize-reset') {
            if (!resetCode || !newPassword) { errorEl.textContent = "Code and new password required."; errorEl.classList.remove('hidden'); return; }
            res = await fetch(`${API_BASE}/auth/reset-password`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ email, reset_token: resetCode, new_password: newPassword })
            });
            data = await res.json();
            if (res.ok) {
                currentAuthMode = 'login';
                updateAuthUI();
                successEl.textContent = "Password updated successfully! Please login.";
                successEl.classList.remove('hidden');
            } else { throw new Error(data.detail); }
        }
    } catch (err) {
        errorEl.textContent = err.message || "An error occurred.";
        errorEl.classList.remove('hidden');
    }
}

function logout() {
    localStorage.removeItem('token');
    localStorage.removeItem('userEmail');
    
    // Scrub SPA State to prevent ghosting between accounts
    allHistoryData = [];
    document.getElementById('historyTableBody').innerHTML = '';
    document.getElementById('reportsListContainer').innerHTML = '';
    
    // Reset Dashboard Stats
    document.getElementById('totalAnalyses').textContent = '—';
    document.getElementById('highRiskCount').textContent = '—';
    document.getElementById('lowRiskCount').textContent = '—';

    checkAuthState();
}

async function authedFetch(url, options = {}) {
    const token = localStorage.getItem('token');
    if (!options.headers) options.headers = {};
    if (token) options.headers['Authorization'] = `Bearer ${token}`;
    return fetch(url, options);
}

// ─── PROFILE LOGIC ───────────────────────────────────────
async function executeChangePassword(e) {
    if (e) e.preventDefault();
    const currPwd = document.getElementById('profileCurrentPwd').value;
    const newPwd = document.getElementById('profileNewPwd').value;
    const confPwd = document.getElementById('profileConfirmNewPwd').value;
    const alertEl = document.getElementById('pwdUpdateAlert');
    
    alertEl.classList.remove('hidden');
    if (newPwd !== confPwd) {
        alertEl.textContent = "New passwords do not match.";
        alertEl.style.color = "var(--danger)";
        return;
    }
    
    try {
        const res = await authedFetch(`${API_BASE}/auth/change-password`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ current_password: currPwd, new_password: newPwd })
        });
        const data = await res.json();
        
        if (res.ok) {
            alertEl.textContent = "Password updated successfully.";
            alertEl.style.color = "var(--success)";
            document.getElementById('changePasswordForm').reset();
        } else {
            alertEl.textContent = data.detail || "Failed to update password.";
            alertEl.style.color = "var(--danger)";
        }
    } catch (err) {
        alertEl.textContent = "Error updating password.";
        alertEl.style.color = "var(--danger)";
    }
}

async function closeAccount() {
    const check = prompt('WARNING: Type "DELETE" to permanently close your account and wipe all history data.');
    if (check !== 'DELETE') return;
    
    try {
        const res = await authedFetch(`${API_BASE}/auth/close-account`, { method: 'DELETE' });
        if (res.ok) {
            alert("Account successfully deleted.");
            logout();
        } else {
            const data = await res.json();
            alert("Failed to delete account: " + data.detail);
        }
    } catch {
        alert("Server error occurred while attempting deletion.");
    }
}

// Update profile headers whenever showing profile section
function renderProfileData() {
    const email = localStorage.getItem('userEmail') || 'User';
    document.getElementById('profileEmailDisplay').textContent = email;
    const namePrefix = email.split('@')[0];
    document.getElementById('profileNameDisplay').textContent = namePrefix.charAt(0).toUpperCase() + namePrefix.slice(1);
    document.querySelector('.avatar-circle').textContent = namePrefix.charAt(0).toUpperCase();
}

// ─── App Init ─────────────────────────────────────────────
document.addEventListener('DOMContentLoaded', () => {
    const form = document.getElementById('uploadForm');
    if (form) form.addEventListener('submit', handleUpload);
    
    const pwdForm = document.getElementById('changePasswordForm');
    if (pwdForm) pwdForm.addEventListener('submit', executeChangePassword);

    checkAuthState();
    loadDashboardStats();
    fetchHistory();
    fetchReports();

    console.log('✅ AI Requirements Analysis V6 loaded.');
});

function escHtml(str) {
    if (str === null || str === undefined) return '';
    return String(str).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
}
function escAttr(str) {
    return String(str || '').replace(/'/g, "\\'");
}
