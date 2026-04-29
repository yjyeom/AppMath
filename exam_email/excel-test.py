from openpyxl import load_workbook
import os

os.chdir(r"D:/salt_data/Salt_Git_2026/AppMath/exam_email")

def read_midterm_row_as_list(file_path: str, i: int) -> list:
	"""엑셀 파일의 midterm 시트에서 i번째 행(1-based)을 리스트로 만들어 출력한다."""
	if i < 1:
		raise ValueError("i는 1 이상의 정수여야 합니다.")

	wb = load_workbook(file_path, data_only=True)
	if "midterm" not in wb.sheetnames:
		raise ValueError("midterm 시트를 찾을 수 없습니다.")

	ws = wb["midterm"]
	rows = list(ws.iter_rows(min_row=i, max_row=i, values_only=True))
	result = list(rows[0]) if rows else []
	print(result)
	return result

if __name__ == "__main__":
	out_list = read_midterm_row_as_list("symm_cipher_v3_20260426.xlsx", 2)
	print(f"이름 {out_list[1]}, 학과 {out_list[2]}, 학번 {out_list[3]}, 이메일 {out_list[len(out_list)-1]}")
	str = f"1번: {out_list[5]}, 2번: {out_list[6]}, 3번: {out_list[7]}, 4번: {out_list[8]}, 5번: {out_list[9]}, 6번: {out_list[10]}"
	print(str)