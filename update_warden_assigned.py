import os

path = r'c:\Users\Hp\Desktop\HostelFoodSystem - Copy\templates\portal_warden.html'
with open(path, 'r', encoding='utf-8') as f:
    content = f.read()

old_block = """                                    <div>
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
                                    </div>"""

new_block = """                                    <div>
                                        {% if f.forwarded_to %}
                                            <span class="badge bg-success"><i class="fas fa-check"></i> Assigned to {{ f.forwarded_to|capitalize }}</span>
                                        {% else %}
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
                                        {% endif %}
                                    </div>"""

if old_block in content:
    content = content.replace(old_block, new_block)
    with open(path, 'w', encoding='utf-8') as f:
        f.write(content)
    print("Updated portal_warden.html with assigned badges")
else:
    print("Could not find old block")
