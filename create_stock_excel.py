'''
엑셀 파일을 생성하여 주식 정보 테이블과 샘플 데이터를 추가하는 스크립트입니다.

이 스크립트를 실행하기 전에 xlwt 라이브러리를 설치해야 합니다:
pip install xlwt
'''

import xlwt

# 새 워크북 생성 및 워크시트 추가
workbook = xlwt.Workbook()
worksheet = workbook.add_sheet('주식 정보')

# 테이블 헤더 정의
headers = ['종목명', '종목코드', '현재가', '등락률']

# 헤더를 첫 번째 행에 쓰기
for col_idx, header in enumerate(headers):
    worksheet.write(0, col_idx, header)

# 샘플 주식 데이터
sample_data = [
    ('삼성전자', '005930', 85000, 1.5),
    ('SK하이닉스', '000660', 130000, -0.5),
    ('NAVER', '035420', 380000, 2.1),
    ('카카오', '035720', 120000, -1.2),
    ('현대차', '005380', 230000, 0.8)
]

# 샘플 데이터를 두 번째 행부터 워크시트에 쓰기
for row_idx, row_data in enumerate(sample_data, start=1):
    for col_idx, cell_data in enumerate(row_data):
        worksheet.write(row_idx, col_idx, cell_data)

# 엑셀 파일로 워크북 저장
output_filename = 'stock.xls'
try:
    workbook.save(output_filename)
    print(f"'{output_filename}' 파일이 성공적으로 생성되었습니다.")
except Exception as e:
    print(f"파일 저장 중 오류가 발생했습니다: {e}")
