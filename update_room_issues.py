import os

path = r'c:\Users\Hp\Desktop\HostelFoodSystem - Copy\templates\admin_room_issues.html'
with open(path, 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Update the header to include the select dropdown
old_header = """        <div class="admin-card attendance-card">
            <div class="card-header-custom d-flex justify-content-between align-items-center">
                <h4 style="font-size: 1.1rem; margin: 0;"><i class="fas fa-list"></i> All Room Issues</h4>
                <span class="badge bg-light text-dark">{{ room_issues|length }}</span>
            </div>"""

new_header = """        <div class="admin-card attendance-card">
            <div class="card-header-custom d-flex justify-content-between align-items-center flex-wrap gap-2">
                <div class="d-flex align-items-center gap-2">
                    <h4 style="font-size: 1.1rem; margin: 0;"><i class="fas fa-list"></i> All Room Issues</h4>
                    <span class="badge bg-light text-dark">{{ room_issues|length }}</span>
                </div>
                <select id="issueFilter" class="form-select form-select-sm" style="width: auto;" onchange="filterIssues()">
                    <option value="all">All Issues</option>
                    <option value="carpenter">Carpenter Work</option>
                    <option value="electrician">Electrician Work</option>
                    <option value="plumber">Plumbing Work</option>
                </select>
            </div>"""

content = content.replace(old_header, new_header)

# 2. Add data-category to the issue row
old_row = """<div class="request-card issue-row" data-issue-id="{{ issue.id }}" data-status="{{ issue.status }}">"""
new_row = """<div class="request-card issue-row" data-issue-id="{{ issue.id }}" data-status="{{ issue.status }}" data-category="{{ issue.issue_type|lower }}">"""

content = content.replace(old_row, new_row)

# 3. Add JS function at the end
js_to_add = """
  function filterIssues() {
      const filter = document.getElementById('issueFilter').value;
      document.querySelectorAll('.issue-row').forEach(row => {
          const cat = row.dataset.category || '';
          if (filter === 'all' || cat.includes(filter)) {
              row.style.setProperty('display', 'block', 'important');
          } else {
              row.style.setProperty('display', 'none', 'important');
          }
      });
  }
</script>"""

content = content.replace("</script>", js_to_add)

with open(path, 'w', encoding='utf-8') as f:
    f.write(content)
print("Updated admin_room_issues.html")
