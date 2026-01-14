def run_warning_engine():
    conn = pyodbc.connect(conn_str)
    cursor = conn.cursor()
    cursor.execute("USE ZhihuishuDB")
    
    # 清除旧预警（重新扫描）
    cursor.execute("DELETE FROM WarningSystem WHERE Status = '待处理'")

    # 1. 扫描学情预警 (进度<40% 且 分数<60)
    cursor.execute("""
        INSERT INTO WarningSystem (StudentID, WarningType, RiskLevel, Reason)
        SELECT StudentID, '学情预警', '高', '进度滞后且测验分数不及格'
        FROM LearningRecords WHERE VideoProgress < 40 OR ChapterTestScore < 60
    """)

    # 2. 扫描诚信预警 (观看时长明显小于总时长 * 进度)
    # 逻辑：如果 进度>80% 但 观看时间 < 总时间的50%，判定为刷课
    cursor.execute("""
        INSERT INTO WarningSystem (StudentID, WarningType, RiskLevel, Reason)
        SELECT L.StudentID, '诚信预警', '极高', '检测到异常跳过行为，观看时长与进度不符'
        FROM LearningRecords L JOIN Courses C ON L.CourseID = C.CourseID
        WHERE L.VideoProgress > 80 AND L.VideoWatchedTime < (C.TotalDuration * 0.5)
    """)
    
    conn.commit()
    conn.close()
