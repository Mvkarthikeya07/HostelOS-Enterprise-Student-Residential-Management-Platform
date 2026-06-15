import os

path = r'c:\Users\Hp\Desktop\HostelFoodSystem - Copy\templates\admin_dashboard.html'
with open(path, 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Add Edit button to Act column
old_btn = """<a href="/delete/{{ item.id }}" class="btn btn-sm btn-danger" style="font-size: 0.75rem; padding: 0.25rem 0.5rem;" onclick="return confirm('Delete?')">
                                        <i class="fas fa-trash-alt"></i>
                                    </a>"""
                                    
new_btn = """<button type="button" class="btn btn-sm btn-outline-primary" style="font-size: 0.75rem; padding: 0.25rem 0.5rem;" data-bs-toggle="modal" data-bs-target="#editMenuModal{{ item.id }}">
                                        <i class="fas fa-edit"></i>
                                    </button>
                                    <a href="/delete/{{ item.id }}" class="btn btn-sm btn-danger" style="font-size: 0.75rem; padding: 0.25rem 0.5rem;" onclick="return confirm('Delete?')">
                                        <i class="fas fa-trash-alt"></i>
                                    </a>"""
                                    
content = content.replace(old_btn, new_btn)

# 2. Add Edit Modal
old_endblock = "{% endblock %}"

edit_modal = """
<!-- Edit Menu Modals -->
{% for item in menu %}
<div class="modal fade" id="editMenuModal{{ item.id }}" tabindex="-1">
    <div class="modal-dialog" style="margin: 1rem auto;">
        <div class="modal-content">
            <div class="modal-header" style="background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%); color: white;">
                <h5 class="modal-title" style="font-size: 1rem;">
                    <i class="fas fa-edit"></i> Edit Menu
                </h5>
                <button type="button" class="btn-close btn-close-white" data-bs-dismiss="modal"></button>
            </div>

            <form method="POST" action="/edit_menu/{{ item.id }}" enctype="multipart/form-data">
                <div class="modal-body" style="padding: 1rem; overflow-y: auto; max-height: 60vh;">
                    <div class="form-group mb-2">
                        <label for="day_{{ item.id }}" class="form-label" style="font-size: 0.9rem;">
                            <i class="fas fa-calendar-day"></i> Day
                        </label>
                        <input
                            id="day_{{ item.id }}"
                            name="day"
                            value="{{ item.day }}"
                            class="form-control"
                            style="font-size: 0.95rem; padding: 0.5rem 0.7rem;"
                            required>
                    </div>

                    <div class="form-group mb-2">
                        <label for="breakfast_{{ item.id }}" class="form-label" style="font-size: 0.9rem;">
                            <i class="fas fa-sun"></i> Breakfast
                        </label>
                        <input
                            id="breakfast_{{ item.id }}"
                            name="breakfast"
                            value="{{ item.breakfast }}"
                            class="form-control"
                            style="font-size: 0.95rem; padding: 0.5rem 0.7rem;"
                            required>
                    </div>

                    <div class="form-group mb-2">
                        <label for="lunch_{{ item.id }}" class="form-label" style="font-size: 0.9rem;">
                            <i class="fas fa-sun" style="color: #f59e0b;"></i> Lunch
                        </label>
                        <input
                            id="lunch_{{ item.id }}"
                            name="lunch"
                            value="{{ item.lunch }}"
                            class="form-control"
                            style="font-size: 0.95rem; padding: 0.5rem 0.7rem;"
                            required>
                    </div>

                    <div class="form-group mb-2">
                        <label for="snacks_{{ item.id }}" class="form-label" style="font-size: 0.9rem;">
                            <i class="fas fa-cookie"></i> Snacks
                        </label>
                        <input
                            id="snacks_{{ item.id }}"
                            name="snacks"
                            value="{{ item.snacks }}"
                            class="form-control"
                            style="font-size: 0.95rem; padding: 0.5rem 0.7rem;">
                    </div>

                    <div class="form-group mb-2">
                        <label for="dinner_{{ item.id }}" class="form-label" style="font-size: 0.9rem;">
                            <i class="fas fa-moon"></i> Dinner
                        </label>
                        <input
                            id="dinner_{{ item.id }}"
                            name="dinner"
                            value="{{ item.dinner }}"
                            class="form-control"
                            style="font-size: 0.95rem; padding: 0.5rem 0.7rem;"
                            required>
                    </div>

                    <div class="form-group mb-3">
                        <label for="image_{{ item.id }}" class="form-label" style="font-size: 0.9rem;">
                            <i class="fas fa-image"></i> Menu Image (Optional)
                        </label>
                        <input
                            type="file"
                            id="image_{{ item.id }}"
                            name="image"
                            class="form-control"
                            accept="image/*"
                            style="font-size: 0.9rem;">
                    </div>
                </div>

                <div class="modal-footer" style="padding: 0.8rem; background-color: #f8f9fa;">
                    <button type="button" class="btn btn-secondary" data-bs-dismiss="modal" style="font-size: 0.9rem;">Cancel</button>
                    <button type="submit" class="btn btn-primary" style="font-size: 0.9rem;">
                        <i class="fas fa-save"></i> Save Changes
                    </button>
                </div>
            </form>
        </div>
    </div>
</div>
{% endfor %}

{% endblock %}
"""

content = content.replace(old_endblock, edit_modal)

with open(path, 'w', encoding='utf-8') as f:
    f.write(content)
print("Updated admin_dashboard.html")
