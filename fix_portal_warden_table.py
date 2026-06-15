import os

path = r'c:\Users\Hp\Desktop\HostelFoodSystem - Copy\templates\portal_warden.html'
with open(path, 'r', encoding='utf-8') as f:
    content = f.read()

# The Photo td starts like this:
old_photo_td = """                            <td>
                                {% if f.image_filename %}
                                    {% if f.type == 'complaint' %}
                                    <a href="/static/uploads/complaint_images/{{ f.image_filename }}" target="_blank"><i class="fas fa-image"></i> View</a>
                                    {% else %}
                                    <a href="/static/uploads/room_issue_images/{{ f.image_filename }}" target="_blank"><i class="fas fa-image"></i> View</a>
                                    {% endif %}
                                {% else %}
                                    <span class="text-muted small">No photo</span>
                                {% endif %}
                            </td>"""

new_rating_td = """                            <td>
                                {% if f.rating %}
                                <span class="text-warning" style="font-size:0.85rem;" title="{{ f.rating_comment }}">
                                    {% for i in range(f.rating) %}&#9733;{% endfor %}{% for i in range(5 - f.rating) %}&#9734;{% endfor %}
                                </span>
                                <br><small class="text-muted" style="font-size:0.7rem; display:inline-block; max-width: 100px; white-space: nowrap; overflow: hidden; text-overflow: ellipsis;">{{ f.rating_comment[:20] }}</small>
                                {% else %}
                                <span class="text-muted small">N/A</span>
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
                            </td>"""

if old_photo_td in content:
    content = content.replace(old_photo_td, new_rating_td)
    with open(path, 'w', encoding='utf-8') as f:
        f.write(content)
    print("Fixed portal_warden.html")
else:
    print("Could not find old_photo_td")
