from loguru import logger
import pathlib
import sys
import os
stdout_fmt = '<cyan>{time:HH:mm:ss,SSS}</cyan> ' \
    '[<level>{level}</level>] ' \
    '<cyan>{thread.name}</cyan> ' \
    '<blue>{module}</blue>:<cyan>{line}</cyan> - ' \
    '<level>{message}</level>'
logfile_fmt = '<light-green>{time:YYYY-MM-DD HH:mm:ss,SSS}</light-green> ' \
    '[<level>{level}</level>] ' \
    '<blue>{module}</blue>.<blue>{function}</blue>:' \
    '<blue>{line}</blue> - <level>{message}</level>'
log_pathDir = pathlib.Path(os.getcwd()).resolve().joinpath('logs')
if not log_pathDir.is_dir():
    log_pathDir.mkdir()
log_path = log_pathDir.joinpath('run.log').resolve()
logger.remove()
if not os.environ.get('PYTHONIOENCODING'):
    os.environ['PYTHONIOENCODING'] = 'utf-8'
logger.add(sys.stderr, level='INFO', format=stdout_fmt, enqueue=True)
if __name__ == "__main__":
    logger.info("test")