import streamlit as st
import pandas as pd

def teacher_dashboard():
    st.title("智慧树学情预警管理后台")
    
    # 连接数据库获取预警列表
    conn = pyodbc.connect(conn_str)
    df = pd.read_sql("SELECT W.*, S.StudentName FROM WarningSystem W JOIN Students S ON W.StudentID = S.StudentID WHERE W.Status = '待处理'", conn)
    
    st.subheader("待处理预警名单")
    
    for index, row in df.iterrows():
        with st.expander(f"{row['WarningType']} - {row['StudentName']} ({row['RiskLevel']}风险)"):
            st.write(f"异常原因: {row['Reason']}")
            comment = st.text_input("教师备注", key=f"txt_{row['WarningID']}")
            
            col1, col2 = st.columns(2)
            if col1.button("确认异常", key=f"confirm_{row['WarningID']}"):
                # 更新数据库，标记为已确认
                cursor = conn.cursor()
                cursor.execute("UPDATE WarningSystem SET Status='已确认', TeacherComment=? WHERE WarningID=?", (comment, row['WarningID']))
                conn.commit()
                st.success("操作成功")
                
            if col2.button("解除误判", key=f"cancel_{row['WarningID']}"):
                # 教师认为没问题，解除预警
                cursor = conn.cursor()
                cursor.execute("UPDATE WarningSystem SET Status='已解除', TeacherComment=? WHERE WarningID=?", (comment, row['WarningID']))
                conn.commit()
                st.info("已解除该预警")

# 运行命令: streamlit run your_script.py
