import os

def update_html_file(filename):
    path = os.path.join(r'c:\Users\Hp\Desktop\HostelFoodSystem - Copy\templates', filename)
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()

    # 1. Change "Review" in table header to "Complain"
    # And add "Student Review" column
    old_th = """<th>Review</th>
                                <th>Photo</th>
                                <th>Status</th>
                                <th>View</th>"""
    
    # We might have "Actions" or "Delete" depending on file. Let's just do it directly.
    if "<th>Review</th>" in content:
        content = content.replace("<th>Review</th>", "<th>Complain</th>\n                                <th>Student Review</th>")

    # 2. Add the td for Student Review
    # In the loop we have:
    # <td>
    #     <div style="max-width: 150px; white-space: nowrap; overflow: hidden; text-overflow: ellipsis;" title="{{ c.message }}">
    #         {{ c.message }}
    #     </div>
    # </td>
    # Let's find this td and append the new td after it.
    
    old_td = """<td>
                                    <div style="max-width: 150px; white-space: nowrap; overflow: hidden; text-overflow: ellipsis;" title="{{ f.message if f else c.message }}">
                                        {{ f.message if f else c.message }}
                                    </div>
                                </td>"""
                                
    # Because variable is `c` in complaints.html and `f` in portal_warden.html, we need to match appropriately.
    var_name = 'c' if 'complaints.html' in filename else 'f'
    
    old_td = f"""<td>
                                    <div style="max-width: 150px; white-space: nowrap; overflow: hidden; text-overflow: ellipsis;" title="{{{{ {var_name}.message }}}}">
                                        {{{{ {var_name}.message }}}}
                                    </div>
                                </td>"""
                                
    new_td = f"""<td>
                                    <div style="max-width: 150px; white-space: nowrap; overflow: hidden; text-overflow: ellipsis;" title="{{{{ {var_name}.message }}}}">
                                        {{{{ {var_name}.message }}}}
                                    </div>
                                </td>
                                <td>
                                    {{% if {var_name}.rating %}}
                                    <span class="text-warning" style="font-size:0.85rem;" title="{{{{ {var_name}.rating_comment }}}}">
                                        {{% for i in range({var_name}.rating) %}}&#9733;{{% endfor %}}{{% for i in range(5 - {var_name}.rating) %}}&#9734;{{% endfor %}}
                                    </span>
                                    <br><small class="text-muted" style="font-size:0.7rem; display:inline-block; max-width: 100px; white-space: nowrap; overflow: hidden; text-overflow: ellipsis;">{{{{ {var_name}.rating_comment[:20] }}}}</small>
                                    {{% else %}}
                                    <span class="text-muted small">N/A</span>
                                    {{% endif %}}
                                </td>"""
    
    content = content.replace(old_td, new_td)
    
    # 3. Change "Review / Feedback:" to "Complain:"
    content = content.replace("Review / Feedback:", "Complain:")
    
    with open(path, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f"Updated {filename}")

update_html_file('complaints.html')
update_html_file('portal_warden.html')
