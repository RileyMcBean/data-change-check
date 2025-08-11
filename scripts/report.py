from jinja2 import Template

def generate_html_report(report_data, output_path):
    """
    Generates an HTML report from a dictionary of data.
    """
    template_str = """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Data Diff Report</title>
        <style>
            body { font-family: sans-serif; margin: 2em; }
            h1, h2 { color: #333; }
            table { border-collapse: collapse; width: 100%; }
            th, td { border: 1px solid #ccc; padding: 8px; text-align: left; }
            th { background-color: #f2f2f2; }
            .summary { border: 1px solid #ccc; padding: 1em; margin-bottom: 1em; background-color: #f9f9f9; }
            .summary p { margin: 0.5em 0; }
            .diff-added { background-color: #e6ffed; }
            .diff-removed { background-color: #ffebe9; }
            .diff-changed { background-color: #fff3cd; }
            .diff-changed .before { text-decoration: line-through; color: #999; }
            .diff-changed .after { color: #000; font-weight: bold; }
        </style>
    </head>
    <body>
        <h1>Data Diff Report</h1>
        <div class="summary">
            <h2>Summary</h2>
            <p><strong>Row Count Change:</strong> {{ row_diff }}</p>
            <p><strong>Added Columns:</strong> {{ added_cols|join(', ') if added_cols else 'None' }}</p>
            <p><strong>Removed Columns:</strong> {{ removed_cols|join(', ') if removed_cols else 'None' }}</p>
        </div>

        <h2>Changed Rows</h2>
        <table>
            <thead>
                <tr>
                    <th>ID</th>
                    <th>Change Type</th>
                    <th>Details</th>
                </tr>
            </thead>
            <tbody>
                {% for row in changed_rows %}
                    {% if row.changes == "New row" %}
                        <tr class="diff-added">
                            <td>{{ row.id }}</td>
                            <td>Added</td>
                            <td>New row added.</td>
                        </tr>
                    {% elif row.changes == "Row removed" %}
                        <tr class="diff-removed">
                            <td>{{ row.id }}</td>
                            <td>Removed</td>
                            <td>Row removed.</td>
                        </tr>
                    {% else %}
                        <tr class="diff-changed">
                            <td>{{ row.id }}</td>
                            <td>Modified</td>
                            <td>
                                <ul>
                                {% for col, values in row.changes.items() %}
                                    <li>
                                        <strong>{{ col }}:</strong>
                                        <span class="before">{{ values[0] }}</span> &rarr; <span class="after">{{ values[1] }}</span>
                                    </li>
                                {% endfor %}
                                </ul>
                            </td>
                        </tr>
                    {% endif %}
                {% endfor %}
            </tbody>
        </table>
    </body>
    </html>
    """
    template = Template(template_str)
    html_content = template.render(**report_data)

    with open(output_path, 'w') as f:
        f.write(html_content)
