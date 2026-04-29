import argparse
import re
import smtplib
from email.message import EmailMessage
import pandas as pd
import os

os.chdir(r"D:/salt_data/Salt_Git_2026/AppMath/exam_email")

#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
symm_cipher_v3_20260426.xlsx 의 midterm 시트를 읽어
학생별 문항 점수(1~16), 총점을 이메일로 발송하는 스크립트.

사용 예:
python SymmCipher_midterm.py \
    --excel symm_cipher_v3_20260426.xlsx \
    --sheet midterm \
    --smtp-host smtp.gmail.com \
    --smtp-port 587 \
    --smtp-user your_id@gmail.com \
    --smtp-pass "앱비밀번호" \
    --sender your_id@gmail.com \
    --dry-run
"""




def normalize_columns(df: pd.DataFrame) -> pd.DataFrame:
        df = df.copy()
        df.columns = [str(c).strip() for c in df.columns]
        return df


def find_column(df: pd.DataFrame, candidates: list[str], required: bool = True) -> str | None:
        cols_lower = {c.lower(): c for c in df.columns}
        for cand in candidates:
                key = cand.lower()
                if key in cols_lower:
                        return cols_lower[key]

        # 부분 일치도 허용
        for c in df.columns:
                lc = c.lower()
                if any(cand.lower() in lc for cand in candidates):
                        return c

        if required:
                raise ValueError(f"필수 컬럼을 찾을 수 없습니다. 후보: {candidates}")
        return None


def detect_score_columns(df: pd.DataFrame) -> list[str]:
        """
        1~16번 점수 컬럼 자동 탐지:
        - '1', '2', ...
        - '1번', '2번', ...
        - 'Q1', 'q2', ...
        """
        mapping: dict[int, str] = {}
        for c in df.columns:
                name = str(c).strip()
                m = re.fullmatch(r"(\d{1,2})번?", name)
                if not m:
                        m = re.fullmatch(r"[Qq]\s*(\d{1,2})", name)
                if m:
                        idx = int(m.group(1))
                        if 1 <= idx <= 16:
                                mapping[idx] = c

        missing = [i for i in range(1, 17) if i not in mapping]
        if missing:
                raise ValueError(f"1~16번 점수 컬럼이 누락되었습니다. 누락: {missing}")

        return [mapping[i] for i in range(1, 17)]


def format_score(v) -> str:
        if pd.isna(v):
                return "-"
        if isinstance(v, float) and v.is_integer():
                return str(int(v))
        return str(v)


def build_mail_body(row: pd.Series, col_name: str, col_dept: str, col_id: str, col_type: str,
                                        score_cols: list[str], col_total: str) -> str:
        scores_text = "\n".join(
                [f"{i}번: {format_score(row[col])}" for i, col in enumerate(score_cols, start=1)]
        )

        body = f"""안녕하세요.

중간고사 성적 안내입니다.

이름: {format_score(row[col_name])}
학과: {format_score(row[col_dept])}
학번: {format_score(row[col_id])}
유형: {format_score(row[col_type])}

[문항별 점수]
{scores_text}

총점: {format_score(row[col_total])}

감사합니다.
"""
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
                '''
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
                '''
                sent += 1

        print(f"완료: 발송(또는 출력) {sent}건, 스킵 {skipped}건")


if __name__ == "__main__":
        main()