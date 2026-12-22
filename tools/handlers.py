# 导入操作系统相关模块
import os
# 导入子进程处理模块
import subprocess
# 从utils模块导入decode_subprocess_output和safe_path函数
from utils import decode_subprocess_output, safe_path
# 从config模块导入文本编码配置
from config import TEXT_ENCODING,WORKDIR
# 从skills模块导入load_skill函数
from skills import load_skill
# 定义run_bash函数，接受一个字符串类型参数command，并返回字符串
def run_bash(command: str) -> str:
    # 如果当前操作系统是Windows且命令是'date'（忽略前后空白并转为小写）
    if os.name == 'nt' and command.strip().lower() == 'date':
        # 将命令更改为Windows下同时输出日期和时间的命令
        command = 'date /t & time /t'
    # 定义危险命令的列表
    dangerous = ['rm -rf /', 'sudo', 'shutdown', 'reboot', '> /dev/']
    # 如果命令中包含任何一个危险命令
    if any(d in command for d in dangerous):
        # 返回错误提示，拦截执行危险命令
        return '错误：危险命令已被拦截'
    # 尝试执行命令，捕获异常
    try:
        # 使用subprocess.run运行命令
        r = subprocess.run(
            command,            # 要执行的命令
            shell=True,         # 在shell中执行
            cwd=os.getcwd(),    # 当前工作目录设置为当前路径
            capture_output=True,# 捕获标准输出和标准错误
            timeout=120,        # 超时时间为120秒
        )
        # 解码输出内容，合并stdout和stderr，并去除首尾空白
        out = decode_subprocess_output((r.stdout or b'') + (r.stderr or b'')).strip()
        # 返回输出内容的前50000个字符，如果无输出则返回'（无输出）'
        return out[:50000] if out else '（无输出）'
    # 捕获超时异常，返回超时错误信息
    except subprocess.TimeoutExpired:
        return '错误：超时（120 秒）'
    # 捕获文件未找到或OS错误，返回详细错误信息
    except (FileNotFoundError, OSError) as e:
        return f'错误：{e}'

# 定义读取文件的处理函数，参数为文件路径和可选的行数限制
def run_read(path: str, limit: int | None = None) -> str:
    # 尝试执行以下代码
    try:
        # 使用safe_path校验并获取文件路径，按指定编码读取内容并按行分割
        lines = safe_path(path).read_text(encoding=TEXT_ENCODING).splitlines()
        # 如果有行数限制且文件总行数超过限制
        if limit and limit < len(lines):
            # 截取前limit行，并在最后添加提示剩余行的说明
            lines = lines[:limit] + [f'...（还有 {len(lines) - limit} 行）']
        # 将行列表拼接为字符串并返回
        return '\n'.join(lines)
    # 捕获所有异常并返回错误信息
    except Exception as e:
        return f'错误：{e}'


# 定义写文件函数，参数为路径和内容
def run_write(path: str, content: str) -> str:
    # 尝试执行以下代码
    try:
        # 使用safe_path校验并获取目标文件路径
        file_path = safe_path(path)
        # 确保文件父目录存在，若不存在则创建
        file_path.parent.mkdir(parents=True, exist_ok=True)
        # 按指定编码写入内容到文件
        file_path.write_text(content, encoding=TEXT_ENCODING)
        # 返回写入成功的提示语句，包括字节数
        return f'已写入 {len(content)} 字节到 {path}'
    # 捕获所有异常并返回错误信息
    except Exception as e:
        return f'错误：{e}'


# 定义编辑文件函数，参数为路径、待替换旧文本、和新文本
def run_edit(path: str, old_text: str, new_text: str) -> str:
    # 尝试执行以下代码
    try:
        # 使用safe_path获取文件路径
        file_path = safe_path(path)
        # 读取文件的全部内容（默认编码）
        text = file_path.read_text()
        # 如果旧文本不在内容中
        if old_text not in text:
            # 返回错误提示，未找到指定文本
            return f'错误：在 {path} 中未找到指定文本'
        # 替换第一次出现的旧文本为新文本，并写回文件
        file_path.write_text(text.replace(old_text, new_text, 1), encoding=TEXT_ENCODING)
        # 返回编辑成功的提示
        return f'已编辑 {path}'
    # 捕获所有异常并返回错误信息
    except Exception as e:
        return f'错误：{e}'


# 定义glob通配符路径匹配函数，参数为模式
def run_glob(pattern: str) -> str:
    # 尝试执行以下代码
    try:
        # 初始化结果列表
        results = []
        # 遍历所有匹配到的路径，根目录为WORKDIR
        for match in g.glob(pattern, root_dir=WORKDIR):
            # 检查匹配到的路径是否相对WORKDIR安全
            if (WORKDIR / match).resolve().is_relative_to(WORKDIR):
                # 将安全的匹配结果加入结果列表
                results.append(match)
        # 如果结果非空，拼接为字符串返回，否则返回无匹配的提示
        return '\n'.join(results) if results else '（无匹配）'
    # 捕获所有异常并返回错误信息
    except Exception as e:
        return f'错误：{e}'

CURRENT_TODOS: list[dict] = []

def run_todo_write(todos: list) -> str:
    global CURRENT_TODOS
    for i, t in enumerate(todos):
        if 'content' not in t or 'status' not in t:
            return f'错误：todos[{i}] 缺少 content 或 status'
        if t['status'] not in ('pending', 'in_progress', 'completed'):
            return f"错误：todos[{i}] 的状态无效：{t['status']}"
    CURRENT_TODOS = todos
    lines = ['\n\x1b[33m## 当前任务\x1b[0m']
    for t in CURRENT_TODOS:
        icon = {'pending': '\x1b[33m等待中\x1b[0m', 'in_progress': '\x1b[36m处理中\x1b[0m', 'completed': '\x1b[32m已完成\x1b[0m'}[t['status']]
        lines.append(f"  [{icon}] {t['content']}")
    print('\n'.join(lines))
    return f'已更新 {len(CURRENT_TODOS)} 个任务'


# 定义TOOL_HANDLERS字典，映射工具名到各自处理函数
TOOL_HANDLERS = {
    'bash': run_bash,#执行shell命令
    'read_file': run_read,#读取文件内容
    'write_file': run_write,#写入文件内容
    'edit_file': run_edit,#编辑文件内容
    'glob': run_glob,#通配符路径匹配
    'todo_write': run_todo_write,#创建并管理当前编码会话的任务列表
   'load_skill': load_skill,#按名称加载技能的完整内容
}