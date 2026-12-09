## base.html
```
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Student Management</title>
    <style>
        * { box-sizing: border-box; }
        body { margin: 0; font-family: Arial, sans-serif; background: #f3f6fb; color: #253047; }
        .container { max-width: 950px; margin: 45px auto; padding: 28px; background: white; border-radius: 12px; box-shadow: 0 4px 18px #1b315015; }
        h1 { margin-top: 0; color: #183b68; }
        .top { display: flex; justify-content: space-between; align-items: center; gap: 12px; flex-wrap: wrap; }
        a, button { display: inline-block; padding: 10px 15px; border: 0; border-radius: 6px; text-decoration: none; cursor: pointer; font-size: 14px; }
        .primary { background: #2463a6; color: white; }
        .edit { background: #e8f1ff; color: #174c85; }
        .delete { background: #ffe9e9; color: #a52828; }
        .cancel { background: #e9edf2; color: #253047; }
        table { width: 100%; border-collapse: collapse; margin-top: 22px; }
        th, td { padding: 13px 10px; border-bottom: 1px solid #e5eaf0; text-align: left; }
        th { background: #f3f7fc; color: #28496f; }
        form p { margin: 16px 0; }
        label { display: block; margin-bottom: 6px; font-weight: bold; }
        input { width: 100%; padding: 11px; border: 1px solid #cbd5e1; border-radius: 6px; }
        .messages { padding: 10px 13px; background: #e8f7ed; color: #176235; border-radius: 6px; }
        .errorlist { color: #b42318; }
        .actions { display: flex; gap: 8px; }
        @media (max-width: 650px) { .container { margin: 15px; padding: 18px; overflow-x: auto; } }
    </style>
</head>
<body>
    <main class="container">
        {% if messages %}
            {% for message in messages %}<p class="messages">{{ message }}</p>{% endfor %}
        {% endif %}
        {% block content %}{% endblock %}
```
## student_confirm_delete.html
```
{% extends "app/base.html" %}
{% block content %}
<h1>Delete Student</h1>
<p>Are you sure you want to delete the record for <strong>{{ student.name }}</strong> ({{ student.roll_number }})?</p>
<form method="post">
    {% csrf_token %}
    <button class="delete" type="submit">Yes, Delete</button>
    <a class="cancel" href="{% url 'student_list' %}">Cancel</a>
</form>
{% endblock %}
```

## student_form.html
```
{% extends "app/base.html" %}
{% block content %}
<h1>{{ page_title }}</h1>
<form method="post">
    {% csrf_token %}
    {{ form.as_p }}
    <button class="primary" type="submit">{{ button_text }}</button>
    <a class="cancel" href="{% url 'student_list' %}">Cancel</a>
</form>
{% endblock %}
```
## student_list.html
'''
{% extends "app/base.html" %}
{% block content %}
<div class="top">
    <h1>Student Records</h1>
    <a class="primary" href="{% url 'student_create' %}">+ Add Student</a>
</div>
{% if students %}
<table>
    <thead>
        <tr><th>Roll Number</th><th>Name</th><th>Email</th><th>Department</th><th>Actions</th></tr>
    </thead>
    <tbody>
        {% for student in students %}
        <tr>
            <td>{{ student.roll_number }}</td>
            <td>{{ student.name }}</td>
            <td>{{ student.email }}</td>
            <td>{{ student.department }}</td>
            <td>
                <div class="actions">
                    <a class="edit" href="{% url 'student_update' student.pk %}">Edit</a>
                    <a class="delete" href="{% url 'student_delete' student.pk %}">Delete</a>
                </div>
            </td>
        </tr>
        {% endfor %}
    </tbody>
</table>
{% else %}
<p>No student records found. Click <strong>Add Student</strong> to create the first record.</p>
{% endif %}
{% endblock %}
'''
