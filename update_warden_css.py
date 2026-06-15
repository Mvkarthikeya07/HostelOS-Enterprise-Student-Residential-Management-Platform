import os

path = r'c:\Users\Hp\Desktop\HostelFoodSystem - Copy\templates\portal_warden.html'
with open(path, 'r', encoding='utf-8') as f:
    content = f.read()

css_to_add = """
        .attendance-actions { position: relative; }
        .btn-mark-attendance {
            padding: 0.3rem 0.6rem;
            font-size: 0.85rem;
            background-color: #f1f5f9;
            color: #475569;
            border: 1px solid #cbd5e1;
            border-radius: 6px;
            transition: all 0.2s;
        }
        .btn-mark-attendance:hover {
            background-color: #e2e8f0;
            color: #1e293b;
        }
        .attendance-menu {
            display: none;
            position: absolute;
            right: 0;
            top: 100%;
            margin-top: 0.25rem;
            background: white;
            border: 1px solid rgba(0,0,0,0.1);
            border-radius: 8px;
            box-shadow: 0 4px 12px rgba(0,0,0,0.15);
            min-width: 150px;
            z-index: 1000;
            overflow: hidden;
        }
        .attendance-menu.show {
            display: block;
            animation: fadeIn 0.2s ease;
        }
        .attendance-menu-item {
            display: block;
            width: 100%;
            text-align: left;
            padding: 0.5rem 1rem;
            border: none;
            background: none;
            font-size: 0.85rem;
            color: #334155;
            transition: all 0.2s;
        }
        .attendance-menu-item:hover { background-color: #f8fafc; }
        .attendance-menu-item i { width: 16px; margin-right: 6px; text-align: center; }
        .mark-present:hover { color: #10b981; }
        .mark-absent:hover { color: #ef4444; }
"""

if "{ position: relative; }" not in content:
    content = content.replace("</style>", css_to_add + "\n    </style>")
    with open(path, 'w', encoding='utf-8') as f:
        f.write(content)
    print("Added CSS for attendance-menu")
else:
    print("CSS already exists")
