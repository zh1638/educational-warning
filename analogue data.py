import pyodbc
import random
from datetime import datetime, timedelta

# 数据库连接配置
conn_str = (
    'DRIVER={ODBC Driver 17 for SQL Server};'
    'SERVER=LAPTOP-UI9TANOD;'
    'DATABASE=zhihuishuDB;' 
    'UID=sa;'
    'PWD=20040516zh'
)

def generate_mock_data():
    conn = pyodbc.connect(conn_str, autocommit=True)
    cursor = conn.cursor()
    
    # 1. 初始化数据库
    cursor.execute("IF NOT EXISTS (SELECT * FROM sys.databases WHERE name = 'ZhihuishuDB') CREATE DATABASE ZhihuishuDB")
    cursor.execute("USE ZhihuishuDB")
    
    # 清空旧数据（仅演示用）
    cursor.execute("DELETE FROM LearningRecords; DELETE FROM WarningSystem; DELETE FROM Students; DELETE FROM Courses;")

    # 2. 插入课程
    cursor.execute("INSERT INTO Courses VALUES ('C01', 'Python数据分析', 40, 72000)")

    # 3. 模拟学生类型
    student_types = ['Normal', 'Lazy', 'Cheater', 'Excellent']
    for i in range(1, 51):
        sid = f'S{i:03d}'
        sname = f'学生_{i}'
        stype = random.choice(student_types)
        cursor.execute("INSERT INTO Students VALUES (?, ?, ?)", (sid, sname, '2021级1班'))

        # 4. 根据类型生成不同的学习行为
        if stype == 'Excellent': # 优秀生
            progress = random.uniform(80, 100)
            score = random.uniform(85, 100)
            watch_time = 72000 * (progress/100) * random.uniform(0.9, 1.1)
            speed = 1.0
        elif stype == 'Lazy': # 厌学（学情预警目标）
            progress = random.uniform(10, 30)
            score = random.uniform(30, 55)
            watch_time = 72000 * (progress/100)
            speed = 1.0
        elif stype == 'Cheater': # 刷课（诚信预警目标）
            progress = 100
            score = random.uniform(60, 90)
            watch_time = 72000 * 0.2 # 实际只看了20%时长，但进度100%
            speed = 2.5
        else: # 普通学生
            progress = random.uniform(50, 80)
            score = random.uniform(60, 80)
            watch_time = 72000 * (progress/100)
            speed = 1.2

        cursor.execute("""
            INSERT INTO LearningRecords (StudentID, CourseID, VideoWatchedTime, VideoProgress, ChapterTestScore, LastAccessTime, WatchSpeed)
            VALUES (?, 'C01', ?, ?, ?, ?, ?)
        """, (sid, int(watch_time), progress, score, datetime.now() - timedelta(days=random.randint(0,30)), speed))

    print("模拟数据生成成功！")
    conn.close()

if __name__ == "__main__":
    generate_mock_data()
