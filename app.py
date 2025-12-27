
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# In-memory storage (for demo purposes)
entries = []
counter = 1

@app.route('/')
def index():
    return render_template('index.html', entries=entries)

@app.route('/add', methods=['GET', 'POST'])
def add():
    global counter
    if request.method == 'POST':
        entry = {
            'id': counter,
            'title': request.form['title'],
            'description': request.form['description'],
            'priority': request.form['priority']
        }
        entries.append(entry)
        counter += 1
        return redirect(url_for('index'))
    return render_template('add.html')

@app.route('/edit/<int:entry_id>', methods=['GET', 'POST'])
def edit(entry_id):
    entry = next((e for e in entries if e['id'] == entry_id), None)
    if not entry:
        return redirect(url_for('index'))

    if request.method == 'POST':
        entry['title'] = request.form['title']
        entry['description'] = request.form['description']
        entry['priority'] = request.form['priority']
        return redirect(url_for('index'))

    return render_template('edit.html', entry=entry)

@app.route('/delete/<int:entry_id>')
def delete(entry_id):
    global entries
    entries = [e for e in entries if e['id'] != entry_id]
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)
