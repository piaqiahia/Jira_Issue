import logging
import pymysql

# 配置logging（输出到stdout，这样docker logs能看到）
logging.basicConfig(
    level = logging.INFO,
    format = "%(asctime)s - %(levelname)s - %(message)s",
    handlers = [logging.StreamHandler()]
)

def test_insert_user():
    # 连接数据库（用Docker服务名mysql-db）
    conn = pymysql.connect(
        host = "mysql-db",
        user = "root",
        password = "root123",
        db = "testdb"
    )
    cursor = conn.cursor()

    try:
        # 执行插入操作
        sql = "INSERT INTO user (name, email) VALUES (%s, %s)"
        user_data = ("dwqeq", "ewqeqw@dsa.qq")
        cursor.execute(sql, user_data)
        conn.commit() # 提交事务
        user_id = cursor.lastrowid # 获取插入的ID

        # 打印日志（关键！要包含操作细节）
        logging.info(f"插入用户成功：ID={user_id}, Name={user_data[0]}, Email={user_data[1]}")

        # 断言：查数据库确认插入
        cursor.execute("SELECT * FROM user WHERE id = %s", (user_id))
        result = cursor.fetchone()
        logging.info(f"数据库查询结果：{result}")

        # 验证数据一致性（日志里的ID和数据库查到的ID一致）
        assert result[0] == user_id, "插入的ID和数据库不一致"
        assert result[1] == user_data[0], "插入的姓名和数据库不一致"
        logging.info("数据一致性验证通过")
    except Exception as e:
        logging.error(f"插入失败：{str(e)}")
        conn.rollback()
        raise e
    finally:
        cursor.close()
        conn.close()

if __name__ == "__main__":
    test_insert_user()