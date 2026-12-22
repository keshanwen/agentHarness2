# 导入操作系统相关的模块
import os
# 导入Path对象用于处理文件路径
from pathlib import Path

# 导入dotenv模块来加载环境变量
from dotenv import load_dotenv
# 导入OpenAI官方python库
from openai import OpenAI

# 加载.env文件中的环境变量，override=True表示覆盖已有环境变量
# 显式指定.env路径为当前脚本所在目录，避免从不同工作目录运行时找不到
load_dotenv(dotenv_path=Path(__file__).parent / '.env', override=True)
# 设置工作目录为当前目录
WORKDIR = Path.cwd()
# Change Code Page 设置命令行编码为UTF-8，UTF-8对应的代码页编号是65001，GBK 对应的代码页编号是 936 
os.system('chcp 65001')
# 设置文本编码为UTF-8
TEXT_ENCODING = 'utf-8'
# 定义默认的最大token数
DEFAULT_MAX_TOKENS = 8000
# 从环境变量中获取主要模型的名称
MODEL_ID = os.environ['MODEL_ID']
# 创建OpenAI客户端对象，使用环境变量中的API密钥和Base URL
client = OpenAI(
    api_key=os.environ['OPENAI_API_KEY'],
    base_url=os.getenv('OPENAI_BASE_URL'),
)

# 设置技能目录为工作目录下的 skills 目录
SKILLS_DIR = WORKDIR / 'skills'