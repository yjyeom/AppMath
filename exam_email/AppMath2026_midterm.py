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
고급응용수학 2026 중간고사 점수 안내 메일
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
        body = f"고급응용수학 2026 중간고사 점수 안내"
        body += "\n\n"
        body += f" 이  름 : {row[1]}\n"
        body += f" 학  과 : {row[2]}\n"
        body += f" 학  번 : {row[3]}\n"
        body += f" 이메일 : {row[4]}\n\n"
        body += f"  1번(5점): {row[5]}, 2번(5점): {row[6]}, 3번(5점): {row[7]}, 4번(5점): {row[8]}, 5번(5점): {row[9]},\n"
        body += f"  6번(5점): {row[10]}, 7번(5점): {row[11]}, 8번(5점): {row[12]}, 9번(5점): {row[13]}, 10번(5점): {row[14]},\n"
        body += f"  11번(10점): {row[15]}, 12번(10점): {row[16]}, 13번(10점): {row[17]}, 14번(10점): {row[18]}, 15번(10점): {row[19]}\n\n"
        body += f" {'총점(100점)':<10}: {row[20]}   (평균: 65.1)"

        #print(body)
        return body     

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

        #==== 앱 패스워드를 입력한다
        app_password = input("앱 패스워드를 입력한 후 Enter 키를 눌러주세요...")

        sent = 0
        for row_idx in range(2, 34):     #32명   
        #for row_idx in range(2, 5):
                rows = list(ws.iter_rows(min_row=row_idx, max_row=row_idx, values_only=True))
                one_student = list(rows[0]) if rows else []

                print(f"\n===({sent+1}) {one_student[1]}===")
                print(one_student)
                print("-" * 60)
                mail_body = make_mail_body(one_student)
                print(mail_body)                
                
                #email_addr = one_student[len(one_student)-1]
                email_addr = one_student[4]
                #-- 실제로 보낼 이메일 주소
                recipient = str(email_addr).strip() if email_addr else ""
                #-- 테스트용으로 나에게 보내기 이메일 주소
                #recipient = "yjyeom@gmail.com"
                subject = f"고급응용수학 2026 - 중간고사 성적 안내"
                
                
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
                                smtp_pass=app_password,
                                sender="yjyeom@gmail.com",
                                recipient=recipient,
                                subject=subject,
                                body=mail_body,
                        )
                sent += 1

                print(f"완료: 발송(또는 출력) {sent}건")


if __name__ == "__main__":
        send_score_email("AppMath_v4_20260506.xlsx", flag_test=False)
        #send_score_email("AppMath_v4_20260506.xlsx", flag_test=True)