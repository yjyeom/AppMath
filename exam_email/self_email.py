import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

def send_email(sender_email, app_password, recipient_email, subject, body):
    """
    Gmail을 통해 이메일을 보내는 함수
    
    Args:
        sender_email (str): 발신자 Gmail 주소
        app_password (str): Gmail App Password
        recipient_email (str): 수신자 이메일 주소
        subject (str): 이메일 제목
        body (str): 이메일 본문
    
    Returns:
        bool: 성공 여부
    """
    try:
        # Gmail SMTP 서버 설정
        server = smtplib.SMTP_SSL("smtp.gmail.com", 465)
        server.login(sender_email, app_password)
        
        # 이메일 구성
        message = MIMEMultipart()
        message["From"] = sender_email
        message["To"] = recipient_email
        message["Subject"] = subject
        message.attach(MIMEText(body, "plain"))
        
        # 이메일 전송
        server.sendmail(sender_email, recipient_email, message.as_string())
        server.quit()
        
        print("이메일이 성공적으로 전송되었습니다.")
        return True
    
    except Exception as e:
        print(f"이메일 전송 실패: {e}")
        return False


# 사용 예시
if __name__ == "__main__":
    send_email(
        sender_email="yjyeom@gmail.com",
        app_password="tsmjftrsnskfyhxr",
        recipient_email="yjyeom@gmail.com",
        subject="테스트 이메일",
        body="안녕하세요! 이것은 테스트 메일입니다."
    )