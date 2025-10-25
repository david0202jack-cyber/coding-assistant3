from flask import Flask, render_template, request, redirect, url_for
import pandas as pd
import math
import os

app = Flask(__name__)

EXCEL_FILE = 'data.xlsx'
ROWS_PER_PAGE = 5

# Excel 파일이 없을 경우 기본 생성
if not os.path.exists(EXCEL_FILE):
    df_init = pd.DataFrame(columns=['ID', 'Name', 'Age', 'City'])
    df_init.to_excel(EXCEL_FILE, index=False)

def load_data():
    return pd.read_excel(EXCEL_FILE)

def save_data(df):
    df.to_excel(EXCEL_FILE, index=False)

@app.route('/')
def index():
    df = load_data()

    # --- 검색 ---
    search = request.args.get('search', '')
    if search:
        df = df[df.apply(lambda row: row.astype(str).str.contains(search, case=False).any(), axis=1)]

    # --- 정렬 ---
    sort_col = request.args.get('sort', None)
    sort_dir = request.args.get('direction', 'asc')
    if sort_col and sort_col in df.columns:
        df = df.sort_values(by=sort_col, ascending=(sort_dir == 'asc'))

    # --- 페이지네이션 ---
    page = int(request.args.get('page', 1))
    total_rows = len(df)
    total_pages = math.ceil(total_rows / ROWS_PER_PAGE)
    start = (page - 1) * ROWS_PER_PAGE
    end = start + ROWS_PER_PAGE
    df_page = df.iloc[start:end]

    return render_template(
        'index.html',
        data=df_page.to_dict(orient='records'),
        columns=df.columns,
        search=search,
        sort_col=sort_col,
        sort_dir=sort_dir,
        page=page,
        total_pages=total_pages
    )

# --- Create ---
@app.route('/add', methods=['POST'])
def add():
    df = load_data()
    new_id = df['ID'].max() + 1 if not df.empty else 1
    new_row = {
        'ID': new_id,
        'Name': request.form['Name'],
        'Age': int(request.form['Age']),
        'City': request.form['City']
    }
    df = pd.concat([df, pd.DataFrame([new_row])], ignore_index=True)
    save_data(df)
    return redirect(url_for('index'))

# --- Update ---
@app.route('/update/<int:id>', methods=['POST'])
def update(id):
    df = load_data()
    idx = df.index[df['ID'] == id]
    if not idx.empty:
        i = idx[0]
        df.at[i, 'Name'] = request.form['Name']
        df.at[i, 'Age'] = int(request.form['Age'])
        df.at[i, 'City'] = request.form['City']
        save_data(df)
    return redirect(url_for('index'))

# --- Delete ---
@app.route('/delete/<int:id>', methods=['POST'])
def delete(id):
    df = load_data()
    df = df[df['ID'] != id]
    save_data(df)
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)
