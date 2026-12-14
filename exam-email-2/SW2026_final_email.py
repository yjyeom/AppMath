import argparse
import re
import smtplib
from email.message import EmailMessage
from openpyxl import load_workbook
import pandas as pd
import os

#os.chdir(r"D:/salt_data/Salt_Git_2026/AppMath/exam-email-2")
#==[CHECK] 작업 디렉토리 확인
os.chdir(r"D:/Salt_Git_2025/AppMath/exam-email-2")

#!/usr/bin/env python3
# -*- coding: utf-8 -*-

'''
보안SW구현 기말 점수 안내 메일
'''


#==[CHECK] 기말고사 점수를 메일 본문으로 만든다.
#==[CHECK] 중간, 과제 점수를 종합한 메일 본문을 만든다.

#-""" 엑셀 파일의 한 행을 리스트로 받아서 메일 본문으로 만들어 출력한다."""
def make_mail_body_1(row: list) -> str:
        str = f" "
        str += f"\n\n 이름 {row[1]}\n 학과 {row[2]}\n 학번 {row[3]}\n 이메일 {row[4]}\n\n"

        str += f"보안SW구현 2026 기말고사 점수\n" 
        str += f"  1번(3점): {row[5]}, 2번(3점): {row[6]}, 3번(3점): {row[7]}, 4번(3점): {row[8]}, 5번(3점): {row[9]}, \n"
        str += f"  6번(15점): {row[10]}, 7번(10점): {row[11]}, 8번(10점): {row[12]},\n"              
        str += f"  9번(10점): {row[13]}, 10번(20점): {row[14]}, 11번(10점): {row[15]}, 12번(10점): {row[16]}\n"              
        str += f" 총점(100점): {row[17]}   (평균: 42점, 중앙값: 42점)\n"
        #print(str)
        return str

def make_mail_body_2(row: list) -> str:
        str = f"\n\n보안SW구현 2026 종합 점수\n"
        str += f"  중간고사(100점): {row[5]}, 기말고사(100점): {row[6]}, \n"
        str += f"  과제1(100점): {row[7]}, 과제1(100점): {row[8]}\n\n"              
        str += f" 반영비율: 중간고사 40%, 기말고사 40%, 과제 10%, 출석 10%\n"                
        str+=f" 점수확인은 이메일(salt@kookmin.ac.kr)로 시간 예약 후(15일까지 가능) 방문하면 됩니다.\n수고했습니다.\n\n"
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
        ws_finalexam = wb["finalexam"]
        if "Total" not in wb.sheetnames:
                raise ValueError("Total 시트를 찾을 수 없습니다.")
        ws_total = wb["Total"]
        
        #==[CHECK] 앱 패스워드를 입력한다
        app_password = input("앱 패스워드를 입력한 후 Enter 키를 눌러주세요...")

        sent = 0
        #==[CHECK] 출력범위 설정 (테스트용과 전체 발송용)
        #for row_idx in range(21, 41):
        for row_idx in range(2, 41):
                rows = list(ws_total.iter_rows(min_row=row_idx, max_row=row_idx, values_only=True))
                one_student_total = list(rows[0]) if rows else []

                rows_total = list(ws_finalexam.iter_rows(min_row=row_idx, max_row=row_idx, values_only=True))
                one_student_finalexam = list(rows_total[0]) if rows_total else []


                mail_body = make_mail_body_1(one_student_finalexam)
                mail_body += make_mail_body_2(one_student_total)
                '''
                print(f"\n===({sent+1}) {one_student_hw1[1]}===")
                print(one_student_hw1)
                print(one_student_midterm)
                print("-" * 60)
                print(mail_body)                
                '''

                #==[CHECK] 메일 수신자 설정
                #email_addr = one_student[len(one_student)-1]
                email_addr = one_student_total[4]
                recipient = str(email_addr).strip() if email_addr else "yjyeom@gmail.com"
                #recipient = "yjyeom@gmail.com"
                #==[CHECK] 메일 제목 설정
                subject = f"보안SW구현 2026 - 기말 성적 안내"
                
                
                if flag_test:
                        # 테스트용 인쇄 (메일은 보내지 않음)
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
        score_file = "SW_20261214_v9.xlsx"

        send_score_email(score_file, flag_test=False) # 실제 발송
        #send_score_email(score_file, flag_test=True) # 테스트용 출력