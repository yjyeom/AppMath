import argparse
import re
import smtplib
from email.message import EmailMessage
from openpyxl import load_workbook
import pandas as pd
import os

#os.chdir(r"D:/salt_data/Salt_Git_2026/AppMath/exam_email")
os.chdir(r"D:/Salt_Git_2025/AppMath/exam_email")

#!/usr/bin/env python3
# -*- coding: utf-8 -*-

'''
대칭키암호 중간고사 점수 안내 메일
'''



#-""" (테스트용) 엑셀 파일의 midterm 시트에서 i번째 행(1-based)을 리스트로 만들어 출력한다."""
def read_midterm_row_as_list(file_path: str, i: int) -> list:
	
	if i < 1:
		raise ValueError("i는 1 이상의 정수여야 합니다.")

	wb = load_workbook(file_path, data_only=True)
	if "midterm" not in wb.sheetnames:
		raise ValueError("midterm 시트를 찾을 수 없습니다.")

	ws = wb["midterm"]
	rows = list(ws.iter_rows(min_row=i, max_row=i, values_only=True))
	result = list(rows[0]) if rows else []
	#print(result)
	return result

#-""" 엑셀 파일의 midtermn의 한 행을 리스트로 받아서 메일 본문으로 만들어 출력한다."""
def make_mail_body(row: list) -> str:
        str = f"대칭키암호 2026 중간고사 점수 안내"
        str += f"\n\n 이름 {row[1]}\n 학과 {row[2]}\n 학번 {row[3]}\n 이메일 {row[22]}\n\n"
        str += f"시험지 유형 [{row[4]}]\n"
        str += f"  1번(3점): {row[5]}, 2번(3점): {row[6]}, 3번(3점): {row[7]}, 4번(3점): {row[8]}, 5번(3점): {row[9]},\n"
        str += f"  6번(3점): {row[10]}, 7번(3점): {row[11]}, 8번(3점): {row[12]}, 9번(3점): {row[13]}, 10번(3점): {row[14]},\n"
        str += f"  11번(10점): {row[15]}, 12번(10점): {row[16]}, 13번(10점): {row[17]}, 14번(15점): {row[18]}, 15번(15점): {row[19]}, 16번(10점): {row[20]}\n\n"
        str += f" 총점(100점): {row[21]}   (평균: 50.22)"

        #print(str)
        return str

def send_email(smtp_host: str, smtp_port: int, smtp_user: str, smtp_pass: str,
                             sender: str, recipient: str, subject: str, body: str):
        msg = EmailMessage()
        msg["From"] = sender
        msg["To"] = recipient
        msg["Subject"] = subject
        msg.set_content(body)

        with smtplib.SMTP(smtp_host, smtp_port) as server:
                server.starttls()
                server.login(smtp_user, smtp_pass)
                server.send_message(msg)
        
#-"""엑셀 파일의 midterm 시트의 정보로 이메일을 보낸다."""        
def send_score_email(excel_file_path: str, flag_test: bool = True):
        wb = load_workbook(excel_file_path, data_only=True)
        if "midterm" not in wb.sheetnames:
                raise ValueError("midterm 시트를 찾을 수 없습니다.")
        ws = wb["midterm"]

        sent = 0
        #for row_idx in range(2, 56):
        for row_idx in range(41, 56):
        #for row_idx in range(2, 5):
                rows = list(ws.iter_rows(min_row=row_idx, max_row=row_idx, values_only=True))
                one_student = list(rows[0]) if rows else []

                print(f"\n===({sent+1}) {one_student[1]}===")
                print(one_student)
                print("-" * 60)
                mail_body = make_mail_body(one_student)
                print(mail_body)                
                
                #email_addr = one_student[len(one_student)-1]
                email_addr = one_student[22]
                recipient = str(email_addr).strip() if email_addr else ""
                #recipient = "yjyeom@gmail.com"
                subject = f"대칭키암호 2026 - 중간고사 성적 안내"
                
                
                if flag_test:
                        print("=" * 60)
                        print(f"TO: {recipient}")
                        print(f"SUBJECT: {subject}")
                        print(mail_body)
                else:
                        send_email(
                                smtp_host="smtp.gmail.com",
                                smtp_port=587,
                                smtp_user="yjyeom@gmail.com",
                                smtp_pass="tsmjftrsnskfyhxr",
                                sender="yjyeom@gmail.com",
                                recipient=recipient,
                                subject=subject,
                                body=mail_body,
                        )
                sent += 1

                print(f"완료: 발송(또는 출력) {sent}건")

'''
def main():
        parser = argparse.ArgumentParser()
        parser.add_argument("--excel", default="symm_cipher_v3_20260426.xlsx")
        parser.add_argument("--sheet", default="midterm")

        parser.add_argument("--smtp-host", default="smtp.gmail.com")
        parser.add_argument("--smtp-port", type=int, default=587)
        parser.add_argument("--smtp-user", default="yjyeom@gmail.com")
        parser.add_argument("--smtp-pass", default="tsmjftrsnskfyhxr")
        parser.add_argument("--sender", default="yjyeom@gmail.com")

        parser.add_argument("--subject", default="[중간고사 성적 안내] {name} 학생")
        parser.add_argument("--dry-run", action="store_true", help="메일 발송 대신 콘솔 출력")
        args = parser.parse_args()

        df = pd.read_excel(args.excel, sheet_name=args.sheet)
        df = normalize_columns(df)

        col_name = find_column(df, ["이름", "성명", "name"])
        col_dept = find_column(df, ["학과", "dept", "department"])
        col_id = find_column(df, ["학번", "student_id", "id"])
        col_type = find_column(df, ["유형", "type"])
        col_total = find_column(df, ["총점", "total", "sum"])
        col_email = find_column(df, ["이메일", "email", "e-mail", "mail"])
        score_cols = detect_score_columns(df)

        sent = 0
        skipped = 0

        for _, row in df.iterrows():
                recipient = str(row[col_email]).strip() if not pd.isna(row[col_email]) else ""
                if not recipient or "@" not in recipient:
                        skipped += 1
                        continue

                name = format_score(row[col_name])
                subject = args.subject.format(name=name)
                body = build_mail_body(row, col_name, col_dept, col_id, col_type, score_cols, col_total)

                if args.dry_run:
                        print("=" * 60)
                        print(f"TO: {recipient}")
                        print(f"SUBJECT: {subject}")
                        print(body)
                
                else:
                        send_email(
                                smtp_host=args.smtp_host,
                                smtp_port=args.smtp_port,
                                smtp_user=args.smtp_user,
                                smtp_pass=args.smtp_pass,
                                sender=args.sender,
                                recipient=recipient,
                                subject=subject,
                                body=body,
                        )
                sent += 1

        print(f"완료: 발송(또는 출력) {sent}건, 스킵 {skipped}건")
'''

if __name__ == "__main__":
        send_score_email("symm_cipher_v3_20260426.xlsx", flag_test=False)
        #send_score_email("symm_cipher_v3_20260426.xlsx", flag_test=True)