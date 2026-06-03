# -*- coding: utf-8 -*-
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Circle, FancyArrowPatch
import numpy as np
import math

# Use sans-serif font
plt.rcParams['font.family'] = 'sans-serif'
plt.rcParams['font.sans-serif'] = ['Segoe UI', 'Arial', 'DejaVu Sans', 'sans-serif']

fig, ax = plt.subplots(figsize=(20, 13))
ax.set_xlim(0, 20)
ax.set_ylim(0, 13)
ax.axis('off')

# Dark navy background
fig.patch.set_facecolor('#050e18')
ax.set_facecolor('#050e18')

def rounded_box(ax, x, y, w, h, facecolor, edgecolor, linewidth=1.5, alpha=1.0, radius=0.15, zorder=2):
    box = FancyBboxPatch((x, y), w, h, boxstyle=f"round,pad=0,rounding_size={radius}",
                         linewidth=linewidth, edgecolor=edgecolor, facecolor=facecolor, alpha=alpha, zorder=zorder)
    ax.add_patch(box)
    return box

def label(ax, x, y, text, fontsize=9.5, color='white', bold=False, ha='center', va='center', zorder=5, fontstyle='normal'):
    weight = 'bold' if bold else 'normal'
    ax.text(x, y, text, fontsize=fontsize, color=color, fontweight=weight, fontstyle=fontstyle, ha=ha, va=va, zorder=zorder)

def arrow(ax, x1, y1, x2, y2, color='#7ec8e3', lw=1.8, style='->', zorder=4, mutation_scale=14):
    ap = FancyArrowPatch((x1, y1), (x2, y2), arrowstyle=style, color=color, lw=lw, mutation_scale=mutation_scale, zorder=zorder)
    ax.add_patch(ap)

def add_dot_grid(ax, x, y, w, h, color='#112236', spacing=0.35):
    xs = np.arange(x + spacing/2, x + w, spacing)
    ys = np.arange(y + spacing/2, y + h, spacing)
    for xi in xs:
        for yi in ys:
            ax.plot(xi, yi, '.', color=color, markersize=1.2, zorder=1, alpha=0.6)

add_dot_grid(ax, 0, 0, 20, 13, spacing=0.4)

ax.text(10, 12.4, 'Requirement Change Analysis Platform V6 - Architecture Diagram',
        fontsize=18.0, color='white', fontweight='bold', ha='center', va='center', zorder=6)

# LAYOUT CONSTANTS
L_LEFT = 0.5
L_W = 13.5
L_CENTER = L_LEFT + L_W / 2
R_LEFT = 14.5
R_W = 5.0
R_CENTER = R_LEFT + R_W / 2

Y_DB = 2.0
H_DB = 1.6
Y_CORE = Y_DB + H_DB + 0.6   # 4.2
H_CORE = 2.8
Y_API = Y_CORE + H_CORE + 0.6 # 7.6
H_API = 1.2
Y_SPA = Y_API + H_API + 0.6   # 9.4
H_SPA = 2.4

Y_EXT = Y_CORE
H_EXT = (Y_API + H_API) - Y_CORE # 8.8 - 4.2 = 4.6

# ════════ LAYER 1 ════════
rounded_box(ax, L_LEFT, Y_SPA, L_W, H_SPA, '#102542', '#3a73b5', linewidth=1.5)
label(ax, L_CENTER, Y_SPA + H_SPA - 0.25, 'LAYER 1: FRONTEND (BROWSER - PORT 3005)', fontsize=11.5, bold=True)

# SPA
spa_w, spa_h = 4.0, H_SPA - 0.7
spa_x, spa_y = L_LEFT + 0.4, Y_SPA + 0.25
rounded_box(ax, spa_x, spa_y, spa_w, spa_h, '#0b1a2e', '#4a9fd4', linewidth=1.0)
# Browser icon
bicon_x, bicon_y = spa_x + 0.6, spa_y + spa_h/2 + 0.2
bicon_w, bicon_h = 0.8, 0.55
ax.add_patch(FancyBboxPatch((bicon_x-bicon_w/2, bicon_y-bicon_h/2), bicon_w, bicon_h, boxstyle='round,pad=0,rounding_size=0.08', facecolor='#050e18', edgecolor='#4a9fd4', lw=1.2, zorder=5))
ax.plot([bicon_x-bicon_w/2, bicon_x+bicon_w/2], [bicon_y+0.05, bicon_y+0.05], color='#4a9fd4', lw=1.0, zorder=6)
ax.add_patch(Circle((bicon_x-0.2, bicon_y+0.16), 0.04, facecolor='#4a9fd4', edgecolor='none', zorder=6))

label(ax, spa_x + 1.3, spa_y + spa_h/2, '• Single Page Application (SPA)\n  [ HTML5 | CSS3 | Vanilla JS ]\n• Glassmorphism Theme', fontsize=9.0, color='#cce5ff', ha='left')

# Buttons
btn_texts = ['Login / Register', 'SRS Upload Form', 'Dashboard', 'History Viewer', 'Profile']
btn_icons = ['->', '^', '[+]', '<->', '[U]']
btn_w, btn_gap = 1.6, 0.2
btns_total_w = 5 * btn_w + 4 * btn_gap
btn_start_x = L_LEFT + L_W - 0.4 - btns_total_w
btn_y, btn_h = Y_SPA + 0.6, 0.9

for i, (text, icon) in enumerate(zip(btn_texts, btn_icons)):
    bx = btn_start_x + i*(btn_w + btn_gap)
    rounded_box(ax, bx, btn_y, btn_w, btn_h, '#183152', '#4a9fd4', linewidth=1.0)
    label(ax, bx + btn_w/2, btn_y + btn_h/2 + 0.15, icon, fontsize=9.0, color='#aaddff')
    label(ax, bx + btn_w/2, btn_y + btn_h/2 - 0.15, text, fontsize=7.5)

# HTTPS Arrow
ax.plot([L_CENTER, L_CENTER], [Y_SPA, Y_API+H_API], color='#4a9fd4', lw=2.0, zorder=4)
ax.plot([L_CENTER-0.08, L_CENTER, L_CENTER+0.08], [Y_API+H_API+0.15, Y_API+H_API, Y_API+H_API+0.15], color='#4a9fd4', lw=2.0, zorder=4)
bg_box = FancyBboxPatch((L_CENTER-1.5, Y_API+H_API+0.1), 3.0, 0.4, boxstyle='round,pad=0,rounding_size=0.1', facecolor='#050e18', edgecolor='none', zorder=4)
ax.add_patch(bg_box)
label(ax, L_CENTER, Y_API+H_API + 0.3, 'HTTPS / JSON REST', fontsize=9.0, color='#cce5ff', bold=True)


# ════════ LAYER 2 ════════
rounded_box(ax, L_LEFT, Y_API, L_W, H_API, '#0c383e', '#2dbfbf', linewidth=1.5)
label(ax, L_CENTER, Y_API + H_API - 0.25, 'LAYER 2: API GATEWAY (FASTAPI - PORT 8000)', fontsize=11.5, bold=True)

# Lightning
lx, ly = L_LEFT + 0.7, Y_API + H_API/2 - 0.1
px, py = [lx-0.1, lx+0.15, lx, lx+0.1, lx-0.15, lx], [ly+0.3, ly+0.3, ly+0.05, ly+0.05, ly-0.3, ly-0.3]
ax.fill(px, py, color='#ffe066', zorder=5)
ax.plot(px, py, color='#ffcc00', lw=1.0, zorder=6)

# Gateway Chips
chips = ['Uvicorn ASGI Server', 'CORS Middleware', 'JWT (HS256) Authentication', 'Input Validation']
chip_w_list = [2.2, 2.0, 3.0, 2.0]
cx = L_CENTER - (sum(chip_w_list)+3*0.4)/2
for chip, cw in zip(chips, chip_w_list):
    rounded_box(ax, cx, Y_API+0.2, cw, 0.5, '#12484f', '#2dbfbf', linewidth=1.0)
    label(ax, cx+cw/2, Y_API+0.45, chip, fontsize=9.0, color='#ccffff')
    cx += cw + 0.4

arrow(ax, 3.75, Y_API, 3.75, Y_CORE+H_CORE, color='#2dbfbf', lw=2.0)
arrow(ax, 10.75, Y_API, 10.75, Y_CORE+H_CORE, color='#2dbfbf', lw=2.0)


# ════════ LAYER 3 & 4 ════════
L3_W, L4_W = 6.4, 6.7
L3_X, L4_X = L_LEFT, L_LEFT + L_W - 6.7

rounded_box(ax, L3_X, Y_CORE, L3_W, H_CORE, '#12243d', '#3a73b5', linewidth=1.5)
label(ax, L3_X+L3_W/2, Y_CORE+H_CORE-0.25, 'LAYER 3: SERVICE LAYER\n(BUSINESS LOGIC ROUTING)', fontsize=11.0, bold=True)

sub_w, sub_h = (L3_W - 3*0.4)/2, 0.8
auth_x = L3_X + 0.4
anal_x = auth_x + sub_w + 0.4
sub_y2 = Y_CORE + 1.2
hist_w, hist_h = L3_W - 2*0.4, 0.6
hist_y = Y_CORE + 0.3

rounded_box(ax, auth_x, sub_y2, sub_w, sub_h, '#183152', '#4a9fd4', linewidth=1.0)
label(ax, auth_x+sub_w/2, sub_y2+sub_h/2+0.12, 'AUTH SERVICE', fontsize=9.0, bold=True)
label(ax, auth_x+sub_w/2, sub_y2+sub_h/2-0.12, '(api/auth)', fontsize=7.5, color='#aaddff')

rounded_box(ax, anal_x, sub_y2, sub_w, sub_h, '#183152', '#4a9fd4', linewidth=1.0)
label(ax, anal_x+sub_w/2, sub_y2+sub_h/2+0.12, 'ANALYSIS SERVICE', fontsize=9.0, bold=True)
label(ax, anal_x+sub_w/2, sub_y2+sub_h/2-0.12, '(api/analysis)', fontsize=7.5, color='#aaddff')

rounded_box(ax, auth_x, hist_y, hist_w, hist_h, '#183152', '#4a9fd4', linewidth=1.0)
label(ax, auth_x+hist_w/2, hist_y+hist_h/2+0.08, 'HISTORY SERVICE', fontsize=9.0, bold=True)
label(ax, auth_x+hist_w/2, hist_y+hist_h/2-0.12, '(api/hist)', fontsize=7.5, color='#aaddff')

# L4
rounded_box(ax, L4_X, Y_CORE, L4_W, H_CORE, '#0c3b1f', '#2ecc71', linewidth=1.5)
label(ax, L4_X+L4_W/2, Y_CORE+H_CORE-0.25, 'LAYER 4: CORE ANALYSIS ENGINE', fontsize=11.0, bold=True)

nlp_w = (L4_W - 3*0.4)/2
nlp_x = L4_X + 0.4
ml_x = nlp_x + nlp_w + 0.4
l4_ch, l4_cy = H_CORE - 0.7, Y_CORE + 0.25

rounded_box(ax, nlp_x, l4_cy, nlp_w, l4_ch, '#124c29', '#2ecc71', linewidth=1.0)
label(ax, nlp_x+nlp_w/2, l4_cy+l4_ch-0.25, 'NLP ENGINE', fontsize=9.0, bold=True)
label(ax, nlp_x+nlp_w/2, l4_cy+l4_ch-0.45, '(spaCy + TF-IDF)', fontsize=7.5, color='#88ffcc')
label(ax, nlp_x+nlp_w/2, l4_cy+l4_ch/2-0.3, '• Sentence Segmentation\n• Cosine Similarity Diffs', fontsize=7.5, color='#ccffee')

rounded_box(ax, ml_x, l4_cy, nlp_w, l4_ch, '#124c29', '#2ecc71', linewidth=1.0)
label(ax, ml_x+nlp_w/2, l4_cy+l4_ch-0.25, 'ML PREDICTOR', fontsize=9.0, bold=True)

tx, ty = ml_x + nlp_w/2 - 0.8, l4_cy + l4_ch/2 - 0.2
ax.add_patch(Circle((tx, ty), 0.25, facecolor='#196939', edgecolor='#2ecc71', lw=1.5, zorder=5))
ax.plot([tx, tx], [ty-0.35, ty+0.35], color='#2ecc71', lw=1.2, zorder=6)
ax.plot([tx-0.35, tx+0.35], [ty, ty], color='#2ecc71', lw=1.2, zorder=6)
label(ax, tx+0.5, ty, '• Risk (L/M/H)\n• Cost %\n• Sprint Delay\n• Affected Module', fontsize=7.5, color='#ccffee', ha='left')

arrow(ax, L3_X+L3_W, sub_y2+sub_h/2, nlp_x, sub_y2+sub_h/2, color='#4a9fd4', lw=2.0)
arrow(ax, nlp_x+nlp_w, l4_cy+l4_ch/2, ml_x, l4_cy+l4_ch/2, color='#2ecc71', lw=2.0)


# ════════ LAYER 6 ════════
rounded_box(ax, L_LEFT, Y_DB, L_W, H_DB, '#330a0a', '#e74c3c', linewidth=1.5)
label(ax, L_LEFT+2.5, Y_DB+H_DB-0.35, 'LAYER 6: DATABASE LAYER\n(SQLITE + SQLALCHEMY)', fontsize=11.0, bold=True)

db_cx, db_top_y = L_LEFT+0.8, Y_DB+H_DB/2+0.1
for i in range(3):
    ax.add_patch(FancyBboxPatch((db_cx-0.3, db_top_y-i*0.25-0.1), 0.6, 0.2, boxstyle='round,pad=0,rounding_size=0.1', facecolor='#661313', edgecolor='#e74c3c', lw=1.2, zorder=5))

db_chips = ['users table', 'analysis_history table\nrelationship: User (1) : (N) History', 'Hashed Passwords', 'Stored Results']
db_ws = [2.0, 3.6, 2.0, 1.8]
dbx = max(L_CENTER - (sum(db_ws)+3*0.3)/2 + 1.2, L_LEFT + 3.8)
for chip, cw in zip(db_chips, db_ws):
    rounded_box(ax, dbx, Y_DB+0.25, cw, 0.9, '#521010', '#e74c3c', linewidth=1.0)
    label(ax, dbx+cw/2, Y_DB+0.7, chip, fontsize=7.5, color='#ffcccc')
    dbx += cw + 0.3

arrow(ax, 3.75, Y_CORE, 3.75, Y_DB+H_DB, color='#4a9fd4', lw=2.0)
bg_box = FancyBboxPatch((3.75-1.2, Y_DB+H_DB+0.15), 2.4, 0.3, boxstyle='round,pad=0,rounding_size=0.05', facecolor='#050e18', edgecolor='none', zorder=4)
ax.add_patch(bg_box)
label(ax, 3.75, Y_DB+H_DB+0.3, 'Data Persistence / Queries', fontsize=7.5, color='#aaddff')

arrow(ax, 10.75, Y_CORE, 10.75, Y_DB+H_DB, color='#2ecc71', lw=2.0)
bg_box2 = FancyBboxPatch((10.75-1.2, Y_DB+H_DB+0.15), 2.4, 0.3, boxstyle='round,pad=0,rounding_size=0.05', facecolor='#050e18', edgecolor='none', zorder=4)
ax.add_patch(bg_box2)
label(ax, 10.75, Y_DB+H_DB+0.3, 'Data Persistence / Queries', fontsize=7.5, color='#88ffcc')


# ════════ LAYER 5 ════════
rounded_box(ax, R_LEFT, Y_EXT, R_W, H_EXT, '#211504', '#f39c12', linewidth=1.5)
label(ax, R_CENTER, Y_EXT+H_EXT-0.4, 'LAYER 5: EXTERNAL\nSERVICES &\nINTEGRATIONS', fontsize=11.5, bold=True)

scx, scy = R_CENTER, Y_EXT+H_EXT-1.55
for angle in [0, 45, 90, 135]:
    r = math.radians(angle)
    ax.plot([scx-0.45*math.cos(r), scx+0.45*math.cos(r)], [scy-0.45*math.sin(r), scy+0.45*math.sin(r)], color='#f39c12', lw=2.2, zorder=5)

ex_w, ex_x = R_W-0.8, R_LEFT+0.4
gem_y, gem_h = Y_EXT+1.4, 0.9
rounded_box(ax, ex_x, gem_y, ex_w, gem_h, '#402708', '#f39c12', linewidth=1.0)
label(ax, R_CENTER, gem_y+gem_h/2+0.15, 'GOOGLE GEMINI FLASH', fontsize=9.5, bold=True)
label(ax, R_CENTER, gem_y+gem_h/2-0.15, '(Generative AI for Insights)', fontsize=7.5, color='#ffcc88')

gm_y = Y_EXT+0.3
rounded_box(ax, ex_x, gm_y, ex_w, gem_h, '#402708', '#f39c12', linewidth=1.0)
label(ax, R_CENTER, gm_y+gem_h/2+0.15, 'GMAIL SMTP', fontsize=9.5, bold=True)
label(ax, R_CENTER, gm_y+gem_h/2-0.15, '(OTP Emails)', fontsize=7.5, color='#ffcc88')

arrow(ax, L4_X+L4_W, l4_cy+l4_ch/2, R_LEFT, l4_cy+l4_ch/2, color='#f39c12', lw=2.0)


# ════════ LEGEND ════════
leg_w, leg_h = 6.0, 0.6
leg_x, leg_y = L_CENTER - leg_w/2, Y_DB - 1.0
rounded_box(ax, leg_x, leg_y, leg_w, leg_h, '#091524', '#274b73', linewidth=1.0)
label(ax, leg_x+1.0, leg_y+leg_h/2, 'Py Python', fontsize=9.5, color='#4ec9b0', fontstyle='italic')
label(ax, leg_x+3.0, leg_y+leg_h/2, 'JS JavaScript', fontsize=9.5, color='#f0d060', fontstyle='italic')
label(ax, leg_x+5.0, leg_y+leg_h/2, '~ Etc.', fontsize=9.5, color='#77ccff', fontstyle='italic')


# ════════ DECORATIONS ════════
for cx, cy, col, alf in [(19.4, 1.0, 'white', 0.25), (0.6, 12.0, '#5599cc', 0.2), (0.6, 1.0, '#5599cc', 0.2), (19.4, 12.0, 'white', 0.25)]:
    for ang in [0, 45, 90, 135]:
        r = math.radians(ang)
        sz = 0.25
        ax.plot([cx-sz*math.cos(r), cx+sz*math.cos(r)], [cy-sz*math.sin(r), cy+sz*math.sin(r)], color=col, lw=1.5, alpha=alf)


output_path = r'c:\Users\vasau\OneDrive\Desktop\REQUIREMENT_CHANGE_PRD\architecture_diagram_python.png'
plt.savefig(output_path, dpi=200, bbox_inches='tight', facecolor=fig.get_facecolor())
print(f"Saved -> {output_path}")
