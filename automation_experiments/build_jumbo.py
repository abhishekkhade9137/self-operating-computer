import os

root = r'c:\Users\abhis\Videos\Academics'
arc = os.path.join(root, 'Archived_Markdown_Records')
output_file = os.path.join(root, 'JUMBO_MASTER_DOSSIER.md')

files_in_order = [
    ('Candidate Profile, Directives & Active Tracks', 'GEMINI.md'),
    ('Master Academic Calculation & Credit Audit Sheet', 'Academic_Master_Record.md'),
    ('Cumulative Grade Report & Course History', 'Academic_Grade_Report_23BCE0433.md'),
    ('Current Semester Course Registrations & Timetable', 'Current_Semester_Courses.md'),
    ('Fall 2026-2027 Internal Assessment & Marks Breakdown', 'Fall_2026_27_Internal_Marks_Updated.md'),
    ('Master Archive: Communications, Army Interviews & Capstone Registrations', 'SAVED_COMMUNICATIONS_AND_INTERVIEWS_ARCHIVE.md')
]

content_parts = []
content_parts.append('# Complete Academic, Career & Profile Master Dossier\n\n')
content_parts.append('**Candidate:** Abhishek Hanamant Khade (`23BCE0433`) | SCOPE, VIT Vellore  \n')
content_parts.append('**Generated:** November 2026 | **Classification:** Unified Master Vault  \n\n')
content_parts.append('---\n\n')
content_parts.append('## Table of Contents\n\n')

for idx, (title, filename) in enumerate(files_in_order, 1):
    tag = f'part-{idx}-{filename.replace(".md", "").lower()}'
    content_parts.append(f'{idx}. [{title}](#{tag}) (Source: `{filename}`)\n')

content_parts.append('\n---\n\n')

for idx, (section_title, filename) in enumerate(files_in_order, 1):
    p1 = os.path.join(root, filename)
    p2 = os.path.join(arc, filename)
    file_path = p1 if os.path.exists(p1) else p2
    
    with open(file_path, 'r', encoding='utf-8') as f:
        file_body = f.read().strip()
    
    tag = f'part-{idx}-{filename.replace(".md", "").lower()}'
    content_parts.append(f'<a id="{tag}"></a>\n\n')
    content_parts.append(f'# PART {idx}: {section_title}\n')
    content_parts.append(f'> **Source File:** [`{filename}`](file:///{file_path.replace(os.sep, "/")})\n\n')
    content_parts.append(file_body)
    content_parts.append('\n\n---\n\n')

with open(output_file, 'w', encoding='utf-8') as out:
    out.write(''.join(content_parts))

print(f'Successfully compiled {output_file}! Total size: {os.path.getsize(output_file)} bytes')
