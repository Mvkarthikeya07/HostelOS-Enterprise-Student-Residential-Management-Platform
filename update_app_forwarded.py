import os

path = r'c:\Users\Hp\Desktop\HostelFoodSystem - Copy\app.py'
with open(path, 'r', encoding='utf-8') as f:
    content = f.read()

# Replace room_issue append
old_room_append = """        all_feedbacks.append({
            'type': 'room_issue',
            'db_id': i.id,
            'category': i.issue_type,
            'day': '',
            'date': i.issue_date.strftime('%d %b %Y') if i.issue_date else '',
            'time': i.issue_time,
            'message': i.message,
            'image_filename': i.image_filename,
            'status': i.status,
            'submitted_at': i.submitted_at,
            'student_name': i.student.name if i.student else 'Anonymous',
            'room_number': i.room_number or (i.student.room_number if i.student else 'N/A'),
            'rating': i.rating,
            'rating_comment': i.rating_comment
        })"""

new_room_append = """        all_feedbacks.append({
            'type': 'room_issue',
            'db_id': i.id,
            'category': i.issue_type,
            'day': '',
            'date': i.issue_date.strftime('%d %b %Y') if i.issue_date else '',
            'time': i.issue_time,
            'message': i.message,
            'image_filename': i.image_filename,
            'status': i.status,
            'submitted_at': i.submitted_at,
            'student_name': i.student.name if i.student else 'Anonymous',
            'room_number': i.room_number or (i.student.room_number if i.student else 'N/A'),
            'rating': i.rating,
            'rating_comment': i.rating_comment,
            'forwarded_to': i.forwarded_to
        })"""

content = content.replace(old_room_append, new_room_append)

# Replace complaint append
old_comp_append = """        all_feedbacks.append({
            'type': 'complaint',
            'db_id': c.id,
            'category': 'Cook',
            'day': c.day,
            'date': c.feedback_date.strftime('%d %b %Y') if c.feedback_date else '',
            'time': c.feedback_time,
            'message': c.message,
            'image_filename': c.image_filename,
            'status': c.status,
            'submitted_at': c.submitted_at,
            'student_name': c.student_name or 'Anonymous',
            'room_number': c.student.room_number if (c.student and c.student.room_number) else 'N/A',
            'rating': c.rating,
            'rating_comment': c.rating_comment
        })"""

new_comp_append = """        all_feedbacks.append({
            'type': 'complaint',
            'db_id': c.id,
            'category': 'Cook',
            'day': c.day,
            'date': c.feedback_date.strftime('%d %b %Y') if c.feedback_date else '',
            'time': c.feedback_time,
            'message': c.message,
            'image_filename': c.image_filename,
            'status': c.status,
            'submitted_at': c.submitted_at,
            'student_name': c.student_name or 'Anonymous',
            'room_number': c.student.room_number if (c.student and c.student.room_number) else 'N/A',
            'rating': c.rating,
            'rating_comment': c.rating_comment,
            'forwarded_to': 'chief' if c.forwarded_to_chief else None
        })"""

content = content.replace(old_comp_append, new_comp_append)

with open(path, 'w', encoding='utf-8') as f:
    f.write(content)
print("Updated app.py with forwarded_to")
