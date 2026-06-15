import argparse
import re
import smtplib
from email.message import EmailMessage
from openpyxl import load_workbook
import pandas as pd
import os

#os.chdir(r"D:/salt_data/Salt_Git_2026/AppMath/exam_email")
#==[CHECK] 작업 디렉토리 확인
os.chdir(r"D:/Salt_Git_2025/AppMath/exam_email")

#!/usr/bin/env python3
# -*- coding: utf-8 -*-

'''
대칭키암호 기말 점수 안내 메일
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



#==[CHECK] 기말고사 점수를 메일 본문으로 만든다.
#==[CHECK] 중간, 기말, 과제 점수를 종합한 메일 본문을 만든다.

#-""" 엑셀 파일의 midtermn의 한 행을 리스트로 받아서 메일 본문으로 만들어 출력한다."""
def make_mail_body_1(row: list) -> str:
        str = f" "
        str += f"\n\n 이름 {row[1]}\n 학과 {row[2]}\n 학번 {row[3]}\n 이메일 {row[26]}\n\n"
        str += f"대칭키암호 2026 기말고사 점수 안내\n\n"
        str += f"시험지 유형 [{row[4]}]\n"
        str += f"  1번(3점): {row[5]}, 2번(3점): {row[6]}, 3번(3점): {row[7]}, 4번(3점): {row[8]}, 5번(3점): {row[9]},\n"
        str += f"  6번(3점): {row[10]}, 7번(3점): {row[11]}, 8번(3점): {row[12]}, 9번(3점): {row[13]}, 10번(3점): {row[14]},\n"
        str += f" 11번(3점): {row[15]}, 12번(3점): {row[16]}, 13번(3점): {row[17]}, 14번(3점): {row[18]}, 15번(3점): {row[19]}\n"
        str += f" 16번(10점): {row[20]}, 17번(15점): {row[21]}, 18번(10점): {row[22]}, 19번(10점): {row[23]}, 20번(10점): {row[24]}\n\n"
        str += f" 총점(100점): {row[25]}   (평균: 60점)"
        #print(str)
        return str

def make_mail_body_2(row: list) -> str:
        str = f"\n\n== 기말 총점\n"
        str += f"  중간고사(100점): {row[4]}, 기말고사(100점): {row[5]}, 과제(10점): {row[8]}\n\n"             
        str += f"* 반영비율: 중간고사 40%, 기말고사 40%, 과제 10%, 출석 10%\n\n"
        str += f"한학기 동안 대칭키 암호 수업에 고생 많았습니다. 유익한 방학을 보내세요.\n\n"        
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
        
#-"""엑셀 파일의 시트의 정보로 이메일을 보낸다."""        
def send_score_email(excel_file_path: str, flag_test: bool = True):
        wb = load_workbook(excel_file_path, data_only=True)
        if "finalexam" not in wb.sheetnames:
                raise ValueError("finalexam 시트를 찾을 수 없습니다.")
        ws = wb["finalexam"]
        if "Total" not in wb.sheetnames:
                raise ValueError("Total 시트를 찾을 수 없습니다.")
        ws_total = wb["Total"]
        
        #==[CHECK] 앱 패스워드를 입력한다
        app_password = input("앱 패스워드를 입력한 후 Enter 키를 눌러주세요...")

        sent = 0
        #==[CHECK] 출력범위 설정 (테스트용과 전체 발송용)
        #for row_idx in range(2, 56):
        #for row_idx in range(2, 22):
        for row_idx in range(22, 56):
        #for row_idx in range(2, 5):
                rows = list(ws.iter_rows(min_row=row_idx, max_row=row_idx, values_only=True))
                one_student = list(rows[0]) if rows else []

                rows_total = list(ws_total.iter_rows(min_row=row_idx, max_row=row_idx, values_only=True))
                one_student_total = list(rows_total[0]) if rows_total else []


                mail_body = make_mail_body_1(one_student)
                mail_body += make_mail_body_2(one_student_total)
                '''
                print(f"\n===({sent+1}) {one_student[1]}===")
                print(one_student)
                print(one_student_total)
                print("-" * 60)
                print(mail_body)                
                '''

                #email_addr = one_student[len(one_student)-1]
                email_addr = one_student[26]
                recipient = str(email_addr).strip() if email_addr else ""
                #recipient = "yjyeom@gmail.com"
                #==[CHECK] 메일 제목 설정
                subject = f"대칭키암호 2026 - 기말고사 성적 안내"
                
                
                if flag_test:
                        print("=" * 60)
                        print(f"TO: {recipient}")
                        print(f"SUBJECT: {subject}")
                        print(mail_body)
                else:
                        print("=" * 60)
                        print(f"TO: {recipient}")
                        print(f"SUBJECT: {subject}")
                        print(mail_body)

                        send_email(
                                smtp_host="smtp.gmail.com",
                                smtp_port=587,
                                smtp_user="yjyeom@gmail.com",
                                smtp_pass=app_password,  # app passwd
                                sender="yjyeom@gmail.com",
                                recipient=recipient,
                                subject=subject,
                                body=mail_body,
                        )
                sent += 1

                print(f"완료: 발송(또는 출력) {sent}건\n")


if __name__ == "__main__":
        #==[CHECK] 성적 엑셀 파일 확인
        score_file = "symm_cipher_v7_20260615.xlsx"

        send_score_email(score_file, flag_test=False) # 실제 발송
        #send_score_email(score_file, flag_test=True) # 테스트용 출력