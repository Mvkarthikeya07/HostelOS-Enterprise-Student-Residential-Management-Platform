import os

path = r'c:\Users\Hp\Desktop\HostelFoodSystem - Copy\templates\portal_warden.html'
with open(path, 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Remove forward buttons from the table
old_forward_buttons = """                                {% if f.type == 'complaint' and f.status != 'Solved' %}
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
                                {% endif %}"""

if old_forward_buttons in content:
    content = content.replace(old_forward_buttons, "")
    print("Removed forward buttons from table")
else:
    print("Could not find forward buttons in table")

# 2. Add Pending Issues / Complaints cards
# I will filter all_feedbacks in Jinja to find those that are Pending and not forwarded.
# Since we don't have a `forwarded` flag in all_feedbacks right now, I'll use the original models? No, `all_feedbacks` doesn't have it.
# Actually, I can just render the forward buttons on ANY pending issue inside a new card view.
# Wait, if an issue is ALREADY forwarded, should it still have a "Forward Worker" button? The current logic says:
# `{% if f.type == 'room_issue' and f.status != 'Solved' %}`
# So it always shows up if not solved!
# Let's just create a card view for `status == 'Pending'`.

cards_html = """
        <!-- Pending Issues & Complaints (To Forward) -->
        <div class="admin-card mb-4">
            <div class="card-header-custom d-flex justify-content-between align-items-center">
                <h4 style="font-size: 1.1rem; margin: 0;"><i class="fas fa-exclamation-circle"></i> Pending Issues & Complaints</h4>
            </div>
            <div class="card-body p-3">
                <div class="row">
                    {% set has_pending = false %}
                    {% for f in all_feedbacks %}
                        {% if f.status != 'Solved' %}
                        {% set has_pending = true %}
                        <div class="col-md-6 mb-3">
                            <div class="request-card p-3 border rounded shadow-sm">
                                <div class="d-flex justify-content-between align-items-start mb-2">
                                    <div>
                                        <h6 class="mb-0">
                                            {% if 'cook' in f.category|lower %}
                                                <i class="fas fa-utensils text-warning"></i> 
                                            {% elif 'carpenter' in f.category|lower %}
                                                <i class="fas fa-hammer text-secondary"></i> 
                                            {% elif 'electrician' in f.category|lower %}
                                                <i class="fas fa-bolt text-danger"></i> 
                                            {% elif 'plumb' in f.category|lower %}
                                                <i class="fas fa-wrench text-info"></i> 
                                            {% endif %}
                                            {{ f.category }} (#{{ f.db_id }})
                                        </h6>
                                        <small class="text-muted"><i class="fas fa-user"></i> {{ f.student_name }} &middot; Room {{ f.room_number }}</small>
                                    </div>
                                    <span class="badge bg-danger">Pending</span>
                                </div>
                                <p class="mb-2 small" style="white-space: pre-wrap;">{{ f.message }}</p>
                                <div class="d-flex justify-content-between align-items-center mt-3 pt-2 border-top">
                                    <small class="text-muted"><i class="fas fa-clock"></i> {{ f.date }} {{ f.time }}</small>
                                    
                                    <div>
                                        {% if f.type == 'complaint' %}
                                            <button class="btn btn-sm btn-outline-danger" onclick="forwardChief({{ f.db_id }})"><i class="fas fa-share"></i> Forward to Chief</button>
                                        {% endif %}
                                        {% if f.type == 'room_issue' %}
                                            <div class="dropdown d-inline-block">
                                                <button class="btn btn-sm btn-outline-secondary dropdown-toggle" type="button" data-bs-toggle="dropdown">
                                                    <i class="fas fa-share"></i> Forward Worker
                                                </button>
                                                <ul class="dropdown-menu dropdown-menu-end shadow-sm" style="font-size:0.85rem;">
                                                    <li><a class="dropdown-item" href="#" onclick="forwardWorker({{ f.db_id }}, 'carpenter')"><i class="fas fa-hammer text-secondary"></i> Carpenter</a></li>
                                                    <li><a class="dropdown-item" href="#" onclick="forwardWorker({{ f.db_id }}, 'electrician')"><i class="fas fa-bolt text-warning"></i> Electrician</a></li>
                                                    <li><a class="dropdown-item" href="#" onclick="forwardWorker({{ f.db_id }}, 'plumber')"><i class="fas fa-wrench text-info"></i> Plumber</a></li>
                                                </ul>
                                            </div>
                                        {% endif %}
                                    </div>
                                </div>
                            </div>
                        </div>
                        {% endif %}
                    {% endfor %}
                    {% if not has_pending %}
                        <div class="col-12"><p class="text-muted text-center mb-0">No pending complaints or issues.</p></div>
                    {% endif %}
                </div>
            </div>
        </div>

        <!-- Unified Feedback & Complaints -->
"""

# Find where to insert this: right before Unified Feedback & Complaints
old_unified_header = "<!-- Unified Feedback & Complaints -->"
if old_unified_header in content:
    content = content.replace(old_unified_header, cards_html)
    print("Inserted pending cards section")
else:
    print("Could not find Unified Feedback & Complaints section")

with open(path, 'w', encoding='utf-8') as f:
    f.write(content)
print("Saved portal_warden.html")
