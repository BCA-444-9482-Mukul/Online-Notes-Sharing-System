import re

with open('build_report.py', 'r', encoding='utf-8') as f:
    content = f.read()

replacements = [
    (r'<img src="[^"]*gantt_chart[^"]*\.png" alt="Gantt Chart">', 
     r'<p><b>[IMAGE GENERATION PROMPT]</b><br>Modern clean Gantt chart diagram for an Online Notes Sharing System. Showing phases: Requirement Analysis, System Design, Coding, Testing, Deployment over 8 weeks. Professional style, white background, clear labels.<br><b>[INSERT IMAGE HERE]</b></p>\n<img src="/Users/mukulkumar098/.gemini/antigravity/brain/e22f027e-dbba-4727-95b3-a97d88bc33eb/gantt_chart_1776414678911.png" alt="Gantt Chart">'),
    (r'<img src="[^"]*pert_chart[^"]*\.png" alt="PERT Chart">', 
     r'<p><b>[IMAGE GENERATION PROMPT]</b><br>Modern clean PERT chart diagram for an Online Notes Sharing System. Showing critical path of Database Design, Backend PHP Coding, Integration Testing. Professional style, white background, nodes and arrows.<br><b>[INSERT IMAGE HERE]</b></p>\n<img src="/Users/mukulkumar098/.gemini/antigravity/brain/e22f027e-dbba-4727-95b3-a97d88bc33eb/pert_chart_1776414695313.png" alt="PERT Chart">'),
    (r'<img src="[^"]*architecture_diagram[^"]*\.png" alt="System Architecture Diagram">', 
     r'<p><b>[IMAGE GENERATION PROMPT]</b><br>Modern clean system architecture diagram for an Online Notes Sharing System. Showing Presentation Layer (HTML/CSS), Business Logic Layer (PHP), Data Access Layer (MySQL), and File System. Professional style, white background, labeled components with arrows.<br><b>[INSERT IMAGE HERE]</b></p>\n<img src="/Users/mukulkumar098/.gemini/antigravity/brain/e22f027e-dbba-4727-95b3-a97d88bc33eb/architecture_diagram_1776414710809.png" alt="System Architecture Diagram">'),
    (r'<img src="[^"]*dfd_level_0[^"]*\.png" alt="Level 0 DFD">', 
     r'<p><b>[IMAGE GENERATION PROMPT]</b><br>Modern clean Level 0 Data Flow Diagram DFD context diagram for an Online Notes Sharing System. Showing Student User, Faculty/Admin, and Central System process. Professional style, white background, labeled data flows.<br><b>[INSERT IMAGE HERE]</b></p>\n<img src="/Users/mukulkumar098/.gemini/antigravity/brain/e22f027e-dbba-4727-95b3-a97d88bc33eb/dfd_level_0_1776414726424.png" alt="Level 0 DFD">'),
    (r'<img src="[^"]*dfd_level_1[^"]*\.png" alt="Level 1 DFD">', 
     r'<p><b>[IMAGE GENERATION PROMPT]</b><br>Modern clean Level 1 Data Flow Diagram DFD for an Online Notes Sharing System. Showing Registration, Upload Notes, Categorize, Search, Download processes and databases. Professional style, white background, labeled data flows and nodes.<br><b>[INSERT IMAGE HERE]</b></p>\n<img src="/Users/mukulkumar098/.gemini/antigravity/brain/e22f027e-dbba-4727-95b3-a97d88bc33eb/dfd_level_1_1776414751796.png" alt="Level 1 DFD">'),
    (r'<img src="[^"]*er_diagram[^"]*\.png" alt="ER Diagram">', 
     r'<p><b>[IMAGE GENERATION PROMPT]</b><br>Modern clean Entity Relationship Diagram ERD for an Online Notes Sharing System. Showing Users, Notes, and Categories tables with their primary and foreign key relationships. Professional style, white background.<br><b>[INSERT IMAGE HERE]</b></p>\n<img src="/Users/mukulkumar098/.gemini/antigravity/brain/e22f027e-dbba-4727-95b3-a97d88bc33eb/er_diagram_1776414769994.png" alt="ER Diagram">'),
    (r'<img src="[^"]*ui_login[^"]*\.png" alt="Login Screen Mockup">', 
     r'<p><b>[IMAGE GENERATION PROMPT]</b><br>Modern clean UI mockup of a Login screen for an Online Notes Sharing System web application. Featuring email and password fields, blue primary button, light background, minimalist design.<br><b>[INSERT IMAGE HERE]</b></p>\n<img src="/Users/mukulkumar098/.gemini/antigravity/brain/e22f027e-dbba-4727-95b3-a97d88bc33eb/ui_login_1776414788779.png" alt="Login Screen Mockup">'),
    (r'<img src="[^"]*ui_dashboard[^"]*\.png" alt="Dashboard Screen Mockup">', 
     r'<p><b>[IMAGE GENERATION PROMPT]</b><br>Modern clean UI mockup of a Dashboard for an Online Notes Sharing System. Showing a sidebar menu, note categories, and a recent uploads grid of PDF cards. Professional web application interface.<br><b>[INSERT IMAGE HERE]</b></p>\n<img src="/Users/mukulkumar098/.gemini/antigravity/brain/e22f027e-dbba-4727-95b3-a97d88bc33eb/ui_dashboard_1776414807324.png" alt="Dashboard Screen Mockup">'),
]

for pattern, repl in replacements:
    content = re.sub(pattern, repl, content)

with open('build_report.py', 'w', encoding='utf-8') as f:
    f.write(content)

print("Updated build_report.py successfully")
