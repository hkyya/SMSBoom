from pathlib import Path
from utils.log import logger
import sqlite3
class Sql(object):
    def __init__(self, db_path: Path) -> None:
        self.client = sqlite3.connect(
            db_path, timeout=6, check_same_thread=False)
        self.cursor = self.client.cursor()
        self.newTable()
    def newTable(self):
        sql = '''
CREATE TABLE IF NOT EXISTS API200 (
   id INT NULL,
   url           TEXT    NOT NULL,
   primary key (url)
);
            '''
        self.cursor.execute(sql)
        self.client.commit()
    def update(self, url):
        sql = '''
        INSERT INTO API200 (ID,url) VALUES (null,?)
        '''
        try:
            self.cursor.execute(sql, (url,))
            self.client.commit()
            logger.success("插入成功!")
            return True
        except sqlite3.IntegrityError:
            logger.error(f"数据重复!")
            return False
    def select(self) -> list:
        sql = '''
        SELECT url FROM API200;
        '''
        try:
            self.cursor.execute(sql)
            result = self.cursor.fetchall()
            urls = []
            for url in result:
                urls.append(url[0])
            return urls
        except Exception as e:
            logger.error('读取出现错误!', e)
    def __del__(self) -> None:
        logger.info(f"共改变{self.client.total_changes}条数据!,正在关闭数据库连接......")
        self.client.close()