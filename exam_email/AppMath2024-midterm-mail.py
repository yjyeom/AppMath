# -*- coding: utf-8 -*-
"""
Created on 2024-05-10
고급응용수학 중간고사 성적확인 메일 보내기

"""

import smtplib
import openpyxl
import os


host = "smtp.gmail.com"
port = "587"

## 보내는 이메일 주소
senderAddr = "yjyeom@gmail.com"
#recipientAddr = "salt@kookmin.ac.kr"
recipientAddr = "salt@kookmin.ac.kr"


#os.chdir("H:/salt_Prog/MyProg_2021/Exam_Python/AppMath_midterm/result_mail")
#os.chdir("D:/MyProg_2022/Exam_Python/CA_2022")

## Excel 파일이름을 적는다.
wb = openpyxl.load_workbook('AppMath-Score-(20240503)_v3.xlsx', data_only = True)
## 사용할 엑셀파일의 sheet명을 적는다.
sheet1 = wb.get_sheet_by_name('midterm')
sheet2 = wb.get_sheet_by_name('HW1')

s = smtplib.SMTP(host, port)
#s.set_debuglevel(1)
s.ehlo()
s.starttls()
s.ehlo()

## 이메일 계정 ID, PW를 적는다.
#s.login("yjyeom@gmail.com", "mater")



# 텍스트 파일
fout = open('AppMath2024-Midterm.txt', "w", encoding='utf8')

cnt = 0 
for r in range(2,20):
#for r in range(2,4):
    
    # 나에게 보내기 (연습용)
    #recipientAddr = "yjyeom@gmail.com"
    
    ## 이메일 본문을 구성한다.
    cnt = cnt + 1
    text = "고급응용수학 2024 - 중간고사 점수 \n\n"
    
    txt_email = sheet1.cell(row=r, column=4).value
    #print(txt_email, txt_email==None)
    if (txt_email == None) :
        continue
        
    text = text + "학번: " + str(sheet1.cell(row=r, column=3).value) +"\n"
    text = text + "이름: " + sheet1.cell(row=r, column=1).value +"\n"
    text = text + "학과: " + sheet1.cell(row=r, column=2).value +"\n"
    #text = text + "E-Mail: " + sheet1.cell(row=r, column=5).value +"\n"
    text = text + "E-Mail: " + txt_email +"\n"
    text = text + "\n\n [중간고사 점수] -- 100점 만점\n\n"

    text = text + "    1번 (15점): " + \
    str(sheet1.cell(row=r, column=5).value) + "\n"    
    text = text + "    2번 (10점): " + \
    str(sheet1.cell(row=r, column=6).value) + "\n"    
    text = text + "    3번 (15점): " + \
    str(sheet1.cell(row=r, column=7).value) + "\n"    
    text = text + "    4번 (25점): " + \
    str(sheet1.cell(row=r, column=8).value) + "\n"    
    text = text + "    5번 (20점): " + \
    str(sheet1.cell(row=r, column=9).value) + "\n"    
    text = text + "    6번 (20점): " + \
    str(sheet1.cell(row=r, column=10).value) + "\n"    
    text = text + "    총점 (100점): " + \
    str(sheet1.cell(row=r, column=11).value) + "\n\n"
            
        
    text = text + "\n 중간고사 평균은 62.2점, 중간값(median)은 69점입니다.\n\n"       
  
    text = text + "----------------\n\n"    


    text = text + \
    "반영비율: 중간고사(40%), 기말고사(40%), 과제(10%), 출석(10%)\n\n" + \
    "성적확인은 학기내 언제든 이메일로 신청 후 방문하세요.\n\n"
        
    ##화면으로 인쇄해본다.
    print(text)

    fout.write(text)
    
print("학생수 ="+ str(cnt) + "명\n")    
fout.close()
    
"""
s = smtplib.SMTP(host, port)
#s.set_debuglevel(1)
s.ehlo()
s.starttls()
s.ehlo()
s.login("yjyeom@gmail.com", "material!0xanadu")

#msg['Subject'] = "Test 2"
#s.sendmail(senderAddr, [recieientAddr], msg.as_string())
 
s.close() 
"""

