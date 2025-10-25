
import pandas as pd
from flask import Flask, render_template, request, redirect, url_for
import os

app = Flask(__name__)

# Excel file path
EXCEL_FILE = 'stock.xlsx'

def get_df():
    """Reads the excel file and returns a dataframe. 
    If the file doesn't exist, it creates it from the csv."""
    if not os.path.exists(EXCEL_FILE):
        # Read from csv with euc-kr encoding and save as excel
        df_csv = pd.read_csv('stock.csv', encoding='euc-kr')
        df_csv.to_excel(EXCEL_FILE, index=False)
    return pd.read_excel(EXCEL_FILE)

def save_df(df):
    """Saves the dataframe to the excel file."""
    df.to_excel(EXCEL_FILE, index=False)

@app.route('/')
def index():
    df = get_df()
    return render_template('index.html', stocks=df.to_dict('records'))

@app.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        df = get_df()
        new_row = {
            '종목명': request.form['name'],
            '종목코드': request.form['code'],
            '현재가': int(request.form['price']),
            '등락률': float(request.form['change'])
        }
        df = pd.concat([df, pd.DataFrame([new_row])], ignore_index=True)
        save_df(df)
        return redirect(url_for('index'))
    return render_template('add.html')

@app.route('/edit/<int:row_index>', methods=['GET', 'POST'])
def edit(row_index):
    df = get_df()
    row_to_edit = df.iloc[row_index].to_dict()

    if request.method == 'POST':
        # Update the row
        df.loc[row_index, '종목명'] = request.form['name']
        df.loc[row_index, '종목코드'] = request.form['code']
        df.loc[row_index, '현재가'] = int(request.form['price'])
        df.loc[row_index, '등락률'] = float(request.form['change'])
        save_df(df)
        return redirect(url_for('index'))

    return render_template('edit.html', stock=row_to_edit, row_index=row_index)

@app.route('/delete/<int:row_index>')
def delete(row_index):
    df = get_df()
    df = df.drop(df.index[row_index]).reset_index(drop=True)
    save_df(df)
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)
