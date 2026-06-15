import os

app_path = r'c:\Users\Hp\Desktop\HostelFoodSystem - Copy\app.py'

with open(app_path, 'r', encoding='utf-8') as f:
    content = f.read()

parent_code = """
def get_logged_in_parent():
    if 'parent_id' not in session:
        return None
    return Parent.query.get(session['parent_id'])

@app.route('/parent/login', methods=['GET', 'POST'])
def parent_login():
    error = None
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '').strip()
        parent = Parent.query.filter_by(username=username, password=password).first()
        if parent:
            session['parent_id'] = parent.id
            session['parent_name'] = parent.name
            return redirect('/parent/dashboard')
        error = "Invalid username or password"
    return render_template('parent_login.html', error=error)

@app.route('/parent/register', methods=['GET', 'POST'])
def parent_register():
    error = None
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '').strip()
        confirm_password = request.form.get('confirm_password', '').strip()
        name = request.form.get('name', '').strip()
        email = request.form.get('email', '').strip()
        student_name = request.form.get('student_name', '').strip()
        student_email = request.form.get('student_email', '').strip()
        phone_number = request.form.get('phone_number', '').strip()
        security_q1 = request.form.get('security_q1', '').strip()
        security_a1 = request.form.get('security_a1', '').strip()
        security_q2 = request.form.get('security_q2', '').strip()
        security_a2 = request.form.get('security_a2', '').strip()

        if Parent.query.filter_by(username=username).first():
            error = "Username already exists."
        elif Parent.query.filter_by(email=email).first():
            error = "Email already registered."
        elif password != confirm_password:
            error = "Passwords do not match."
        elif not all([username, password, name, email, student_name, student_email, security_q1, security_a1, security_q2, security_a2]):
            error = "Please fill out all required fields."
        else:
            new_parent = Parent(
                username=username,
                password=password,
                name=name,
                email=email,
                student_name=student_name,
                student_email=student_email,
                phone_number=phone_number,
                security_question_1=security_q1,
                security_answer_1=security_a1,
                security_question_2=security_q2,
                security_answer_2=security_a2
            )
            db.session.add(new_parent)
            db.session.commit()
            return redirect('/parent/login')
    return render_template('parent_register.html', error=error)

@app.route('/parent/dashboard')
def parent_dashboard():
    parent = get_logged_in_parent()
    if not parent:
        return redirect('/parent/login')

    student = Student.query.filter_by(email=parent.student_email, name=parent.student_name).first()
    leaves = []
    if student:
        leaves = LeaveRequest.query.filter_by(student_id=student.id).order_by(LeaveRequest.submitted_at.desc()).all()
    
    notifications = Notification.query.filter_by(parent_email=parent.email).order_by(Notification.created_at.desc()).all()

    return render_template('parent_dashboard.html', parent=parent, student=student, leaves=leaves, notifications=notifications)

@app.route('/parent/leave/update', methods=['POST'])
def parent_update_leave():
    parent = get_logged_in_parent()
    if not parent:
        return jsonify({'success': False, 'error': 'Unauthorized'}), 401

    data = request.get_json()
    leave_id = data.get('leave_id')
    status = data.get('status')
    reason = data.get('reason', '').strip()

    if status not in ('Approved', 'Not Approved'):
        return jsonify({'success': False, 'error': 'Invalid status'}), 400

    leave = LeaveRequest.query.get(leave_id)
    if not leave:
        return jsonify({'success': False, 'error': 'Leave request not found'}), 404

    leave.parent_status = status
    if status == 'Not Approved':
        leave.parent_rejection_reason = reason
        leave.status = 'Not Approved'
    db.session.commit()

    return jsonify({'success': True})

@app.route('/parent/notifications/read', methods=['POST'])
def parent_mark_notifications_read():
    parent = get_logged_in_parent()
    if not parent:
        return jsonify({'success': False, 'error': 'Unauthorized'}), 401
    
    Notification.query.filter_by(parent_email=parent.email, is_read=False).update({'is_read': True})
    db.session.commit()
    return jsonify({'success': True})

@app.route('/parent/logout')
def parent_logout():
    session.pop('parent_id', None)
    session.pop('parent_name', None)
    return redirect('/student_parent_hub')

@app.route('/student_parent_hub')
def student_parent_hub():
    return render_template('student_parent_hub.html')

"""

# Insert before def student_login():
target = "@app.route('/student/login', methods=['GET', 'POST'])"
if target in content:
    content = content.replace(target, parent_code + "\n" + target)
    with open(app_path, 'w', encoding='utf-8') as f:
        f.write(content)
    print("Routes added successfully.")
else:
    print("Target not found.")

