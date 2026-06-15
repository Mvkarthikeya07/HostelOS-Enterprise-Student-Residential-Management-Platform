import os

path = r'c:\Users\Hp\Desktop\HostelFoodSystem - Copy\templates\portal_warden.html'
with open(path, 'r', encoding='utf-8') as f:
    content = f.read()

start_marker = "<!-- Room Issues to Forward -->"
end_marker = "<!-- Food Complaints -->"
script_marker = "<script>"

start_idx = content.find(start_marker)
script_idx = content.find(script_marker)

if start_idx != -1 and script_idx != -1:
    before = content[:start_idx]
    after = content[script_idx:]
    
    # We want to keep the closing divs before script
    # Let's find the `</div>\n</div>\n\n<script>` part
    divs_idx = content.rfind("</div>\n</div>\n\n<script>")
    if divs_idx != -1:
        after = content[divs_idx:]
    
    new_section = """
        <!-- Unified Feedback & Complaints -->
        <div class="admin-card mb-4">
            <div class="card-header-custom d-flex justify-content-between align-items-center flex-wrap gap-2">
                <h4 style="font-size: 1.1rem; margin: 0;"><i class="fas fa-list-alt"></i> All Feedback & Complaints</h4>
                <div class="d-flex gap-2">
                    <select id="categoryFilter" class="form-select form-select-sm" style="width: auto;" onchange="filterTable()">
                        <option value="all">All Categories</option>
                        <option value="cook">Cook / Food</option>
                        <option value="carpenter">Carpenter Work</option>
                        <option value="electrician">Electrician Work</option>
                        <option value="plumber">Plumbing Work</option>
                        <option value="general">General Maintenance</option>
                    </select>
                    <button class="btn btn-sm btn-primary" onclick="exportTableToCSV('complaints.csv')"><i class="fas fa-file-csv"></i> Export CSV</button>
                </div>
            </div>
            <div class="card-body p-0" style="overflow-x: auto;">
                <table class="table table-hover align-middle mb-0" id="complaintsTable">
                    <thead class="table-light">
                        <tr>
                            <th>ID</th>
                            <th>Category</th>
                            <th>Day/Date</th>
                            <th>Time</th>
                            <th>Review</th>
                            <th>Photo</th>
                            <th>Status</th>
                            <th>Actions</th>
                        </tr>
                    </thead>
                    <tbody>
                        {% if all_feedbacks %}
                        {% for f in all_feedbacks %}
                        <tr data-category="{{ f.category|lower }}">
                            <td><strong>#{{ f.db_id }}</strong></td>
                            <td>
                                {% if 'cook' in f.category|lower %}
                                    <span class="badge bg-warning text-dark"><i class="fas fa-utensils"></i> Cook</span>
                                {% elif 'carpenter' in f.category|lower %}
                                    <span class="badge bg-secondary"><i class="fas fa-hammer"></i> Carpenter</span>
                                {% elif 'electrician' in f.category|lower %}
                                    <span class="badge bg-danger"><i class="fas fa-bolt"></i> Electrician</span>
                                {% elif 'plumb' in f.category|lower %}
                                    <span class="badge bg-info text-dark"><i class="fas fa-wrench"></i> Plumber</span>
                                {% else %}
                                    <span class="badge bg-primary">{{ f.category }}</span>
                                {% endif %}
                            </td>
                            <td>
                                {% if f.day %}{{ f.day }}<br>{% endif %}
                                <small class="text-muted">{{ f.date }}</small>
                            </td>
                            <td>{{ f.time }}</td>
                            <td>
                                <div style="max-width: 200px; white-space: nowrap; overflow: hidden; text-overflow: ellipsis;" title="{{ f.message }}">
                                    {{ f.message }}
                                </div>
                                {% if f.type == 'complaint' and f.status != 'Solved' %}
                                    <button class="btn btn-xs btn-outline-danger mt-1 px-2 py-0" onclick="forwardChief({{ f.db_id }})"><i class="fas fa-share"></i> Forward to Chief</button>
                                {% endif %}
                                {% if f.type == 'room_issue' and f.status != 'Solved' %}
                                    <div class="dropdown d-inline-block mt-1">
                                        <button class="btn btn-xs btn-outline-secondary dropdown-toggle px-2 py-0" type="button" data-bs-toggle="dropdown">
                                            <i class="fas fa-share"></i> Forward Worker
                                        </button>
                                        <ul class="dropdown-menu dropdown-menu-sm" style="font-size:0.85rem;">
                                            <li><a class="dropdown-item" href="#" onclick="forwardWorker({{ f.db_id }}, 'carpenter')">Carpenter</a></li>
                                            <li><a class="dropdown-item" href="#" onclick="forwardWorker({{ f.db_id }}, 'electrician')">Electrician</a></li>
                                            <li><a class="dropdown-item" href="#" onclick="forwardWorker({{ f.db_id }}, 'plumber')">Plumber</a></li>
                                        </ul>
                                    </div>
                                {% endif %}
                            </td>
                            <td>
                                {% if f.image_filename %}
                                    {% if f.type == 'complaint' %}
                                    <a href="/static/uploads/complaint_images/{{ f.image_filename }}" target="_blank"><i class="fas fa-image"></i> View</a>
                                    {% else %}
                                    <a href="/static/uploads/room_issue_images/{{ f.image_filename }}" target="_blank"><i class="fas fa-image"></i> View</a>
                                    {% endif %}
                                {% else %}
                                    <span class="text-muted small">No photo</span>
                                {% endif %}
                            </td>
                            <td>
                                {% if f.status == 'Solved' %}
                                    <span class="text-success fw-bold"><i class="fas fa-check-circle"></i> Solved</span>
                                {% elif f.status == 'Planning' %}
                                    <span class="text-warning fw-bold"><i class="fas fa-clock"></i> In Progress</span>
                                {% else %}
                                    <span class="text-muted"><i class="fas fa-hourglass-half"></i> Pending</span>
                                {% endif %}
                            </td>
                            <td>
                                <button class="btn btn-sm btn-outline-danger" onclick="deleteFeedback('{{ f.type }}', {{ f.db_id }})">
                                    <i class="fas fa-trash"></i> Delete
                                </button>
                            </td>
                        </tr>
                        {% endfor %}
                        {% else %}
                        <tr>
                            <td colspan="8" class="text-center text-muted py-4">No complaints or feedback found.</td>
                        </tr>
                        {% endif %}
                    </tbody>
                </table>
            </div>
        </div>
"""
    
    with open(path, 'w', encoding='utf-8') as f:
        f.write(before + new_section + "    " + after)
    print("Replaced successfully")
else:
    print("Markers not found")
