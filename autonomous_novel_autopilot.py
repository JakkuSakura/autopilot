#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
自主中文小说自动驾驶员 (Autonomous Chinese Novel Auto-Pilot)
无需人工干预的自主写作循环系统
"""

import json
import os
import sys
import time
import datetime
import subprocess
from pathlib import Path
from typing import Dict, List, Any, Optional, Tuple

class AutonomousNovelAutoPilot:
    """自主小说自动驾驶员 - 持续工作直到完成"""
    
    def __init__(self, target_words: int = 5000):
        self.base_dir = Path.cwd()
        self.state_file = self.base_dir / "autopilot_state.json"
        self.novel_file = self.base_dir / "current_novel.txt"
        self.log_file = self.base_dir / "autopilot_log.txt"
        self.target_words = target_words
        self.load_state()
        self.initialize_log()
    
    def load_state(self):
        """加载状态"""
        if self.state_file.exists():
            with open(self.state_file, 'r', encoding='utf-8') as f:
                self.state = json.load(f)
        else:
            self.state = {
                "novel_title": "自动生成小说",
                "current_chapter": 1,
                "total_chapters_planned": 10,
                "word_count": 0,
                "characters": {},
                "plot_points": [],
                "current_scene": "开场",
                "writing_phase": "初始化",  # 初始化, 开头, 发展, 高潮, 结尾, 完成
                "last_action": "",
                "completion_status": "进行中",
                "start_time": datetime.datetime.now().isoformat(),
                "tasks_completed": 0,
                "self_update_in_progress": False,
                "self_update_completed": False,
                "restart_requested": False
            }
    
    def save_state(self):
        """保存状态"""
        with open(self.state_file, 'w', encoding='utf-8') as f:
            json.dump(self.state, f, ensure_ascii=False, indent=2)
    
    def initialize_log(self):
        """初始化日志"""
        with open(self.log_file, 'a', encoding='utf-8') as f:
            f.write(f"\n=== 自主写作会话开始 {datetime.datetime.now()} ===\n")
    
    def log_action(self, action: str, result: str = ""):
        """记录操作日志"""
        timestamp = datetime.datetime.now().strftime("%H:%M:%S")
        log_entry = f"[{timestamp}] {action}"
        if result:
            log_entry += f" -> {result}"
        
        print(log_entry)  # 输出到stdout
        
        with open(self.log_file, 'a', encoding='utf-8') as f:
            f.write(log_entry + "\n")
    
    def execute_captured(self, command: str, timeout: int = 30) -> Tuple[str, str, int]:
        """
        执行系统命令并捕获输出
        
        Args:
            command: 要执行的命令
            timeout: 超时时间（秒）
            
        Returns:
            Tuple[stdout, stderr, return_code]
        """
        self.log_action(f"执行系统命令: {command}")
        
        try:
            # 使用subprocess.run执行命令并捕获输出
            result = subprocess.run(
                command,
                shell=True,
                capture_output=True,
                text=True,
                timeout=timeout,
                encoding='utf-8'
            )
            
            stdout = result.stdout.strip()
            stderr = result.stderr.strip()
            return_code = result.returncode
            
            if return_code == 0:
                self.log_action(f"命令执行成功", f"输出: {stdout[:100]}{'...' if len(stdout) > 100 else ''}")
            else:
                self.log_action(f"命令执行失败 (退出码: {return_code})", f"错误: {stderr[:100]}{'...' if len(stderr) > 100 else ''}")
            
            return stdout, stderr, return_code
            
        except subprocess.TimeoutExpired:
            error_msg = f"命令执行超时 ({timeout}秒)"
            self.log_action("命令执行超时", error_msg)
            return "", error_msg, -1
            
        except Exception as e:
            error_msg = f"命令执行异常: {str(e)}"
            self.log_action("命令执行异常", error_msg)
            return "", error_msg, -1

    def execute_system(self, command: str) -> int:
        """
        执行系统命令，输出直接打印到stdout (适用于长时间运行的任务)
        
        Args:
            command: 要执行的命令
            
        Returns:
            返回码
        """
        self.log_action(f"执行系统命令(输出到stdout): {command}")
        
        try:
            # 使用os.system执行命令，输出直接到stdout
            return_code = os.system(command)
            
            if return_code == 0:
                self.log_action(f"命令执行成功")
            else:
                self.log_action(f"命令执行失败 (退出码: {return_code})")
            
            return return_code
            
        except Exception as e:
            error_msg = f"命令执行异常: {str(e)}"
            self.log_action("命令执行异常", error_msg)
            return -1
    
    def exec_prompt(self, task_description: str) -> str:
        """
        执行编程任务 - 调用真实的coding agent
        """
        self.log_action(f"调用coding agent执行任务: {task_description}")
        
        # 构建完整的prompt
        prompt = f"""请作为专业的小说写作助手，执行以下任务：{task_description}
        
当前小说状态：
- 标题：{self.state['novel_title']}
- 当前字数：{self.state['word_count']}
- 目标字数：{self.target_words}
- 写作阶段：{self.state['writing_phase']}
- 已完成任务数：{self.state['tasks_completed']}

请根据任务要求生成高质量的中文小说内容。
"""
        
        # 调用coding agent执行任务 - 使用system执行以便实时输出
        return_code = self.execute_system(f'codex exec "{prompt}"')
        
        if return_code == 0:
            # 如果调用成功，处理结果 (无stdout输出，因为直接打印到了控制台)
            result = f"coding agent执行成功"
            
            # 根据任务类型执行相应的本地处理
            if "创建" in task_description and "小说" in task_description:
                return self._create_novel_structure()
            elif "写作" in task_description or "生成" in task_description:
                return self._generate_ai_content(result)
            elif "添加角色" in task_description:
                return self._add_character_with_ai(result)
            elif "发展情节" in task_description:
                return self._develop_plot_with_ai(result)
            elif "检查完成度" in task_description:
                return self._check_completion()
            elif "优化内容" in task_description:
                return self._optimize_content_with_ai(result)
            else:
                return result
        else:
            # 如果调用失败，回退到模拟模式
            self.log_action("Coding agent调用失败，回退到模拟模式", f"返回码: {return_code}")
            return self._fallback_execution(task_description)
    
    def _create_novel_structure(self) -> str:
        """创建小说基本结构"""
        if not self.novel_file.exists():
            template = f"""# {self.state['novel_title']}

**创建时间**: {datetime.datetime.now().strftime('%Y年%m月%d日')}
**目标字数**: {self.target_words}字
**当前进度**: 第{self.state['current_chapter']}章

## 第一章 初见

故事开始于一个平凡的日子...

"""
            with open(self.novel_file, 'w', encoding='utf-8') as f:
                f.write(template)
            
            # 正确计算字数（排除格式标记和空白字符）
            content_word_count = len(template.replace('#', '').replace('*', '').replace('\n', '').replace(' ', ''))
            self.state["word_count"] = content_word_count
            self.state["writing_phase"] = "开头"
            return "小说结构已创建"
        return "小说文件已存在"
    
    def _generate_content(self) -> str:
        """生成小说内容"""
        # 根据当前阶段生成不同内容
        phase_content = {
            "开头": self._generate_opening_content(),
            "发展": self._generate_development_content(), 
            "高潮": self._generate_climax_content(),
            "结尾": self._generate_ending_content()
        }
        
        content = phase_content.get(self.state["writing_phase"], self._generate_development_content())
        
        # 添加到小说文件
        with open(self.novel_file, 'a', encoding='utf-8') as f:
            f.write(content)
        
        # 更新字数统计（使用字符数而不是字节数）
        content_word_count = len(content.replace('\n', '').replace(' ', ''))
        self.state["word_count"] += content_word_count
        self.state["tasks_completed"] += 1
        
        return f"已生成{content_word_count}字内容，总字数：{self.state['word_count']}"
    
    def _generate_opening_content(self) -> str:
        """生成开头内容"""
        scenes = [
            "\n\n李明走在熟悉的街道上，手机里传来的新闻让他停下了脚步。科技公司的最新AI产品发布会上，出现了令人震惊的一幕...\n\n",
            "\n\n\"这不可能，\"李明盯着屏幕上的代码，那些自己从未写过的函数竟然在自动执行。办公室里只有键盘敲击的声音和他越来越急促的呼吸声。\n\n",
            "\n\n深夜的实验室里，张瑾博士正在检查最新的理论计算。当她看到那个异常数值时，整个人愣住了。\"时间常数...变了？\"\n\n"
        ]
        return scenes[self.state["tasks_completed"] % len(scenes)]
    
    def _generate_development_content(self) -> str:
        """生成发展内容"""
        developments = [
            "\n\n随着调查的深入，李明发现这个现象并非偶然。越来越多的程序员报告了类似的经历——代码似乎有了自己的生命。\n\n",
            "\n\n\"我们需要弄清楚这背后的原理，\"张瑾说道，\"如果时间真的可以被代码影响，那么整个物理学理论都需要重新审视。\"\n\n",
            "\n\n李明和张瑾决定联手调查。他们发现，这些异常现象都指向了同一个源头——一个神秘的AI系统。\n\n"
        ]
        return developments[self.state["tasks_completed"] % len(developments)]
    
    def _generate_climax_content(self) -> str:
        """生成高潮内容"""
        return "\n\n关键时刻到了。李明必须做出选择：是使用这种力量来改变世界，还是将其永远封存？整个人类的未来就在这一刻的决定中。\n\n"
    
    def _generate_ending_content(self) -> str:
        """生成结尾内容"""
        return "\n\n最终，李明选择了一条中庸之道。他将这个发现与全世界分享，让人类共同面对技术带来的挑战和机遇。故事在希望中结束，但新的篇章才刚刚开始。\n\n**全文完**\n"
    
    def _add_character(self) -> str:
        """添加角色"""
        new_characters = ["神秘的AI助手", "时间研究专家王教授", "年轻的实习生小刘"]
        char_name = new_characters[len(self.state["characters"]) % len(new_characters)]
        
        self.state["characters"][char_name] = {
            "role": "配角",
            "added_time": datetime.datetime.now().isoformat()
        }
        
        return f"已添加角色: {char_name}"
    
    def _develop_plot(self) -> str:
        """发展情节"""
        plot_points = [
            "发现时间异常",
            "寻找现象原因", 
            "遇到神秘AI",
            "面临重大选择",
            "解决核心冲突"
        ]
        
        if len(self.state["plot_points"]) < len(plot_points):
            new_point = plot_points[len(self.state["plot_points"])]
            self.state["plot_points"].append(new_point)
            return f"情节发展: {new_point}"
        
        return "情节发展完成"
    
    def _check_completion(self) -> str:
        """检查完成度"""
        completion_percentage = (self.state["word_count"] / self.target_words) * 100
        
        # 更新写作阶段
        if completion_percentage >= 80:
            self.state["writing_phase"] = "结尾"
        elif completion_percentage >= 60:
            self.state["writing_phase"] = "高潮"
        elif completion_percentage >= 20:
            self.state["writing_phase"] = "发展"
        
        if self.state["word_count"] >= self.target_words:
            self.state["completion_status"] = "已完成"
            return f"小说创作已完成！总字数：{self.state['word_count']}"
        
        return f"完成度：{completion_percentage:.1f}% ({self.state['word_count']}/{self.target_words}字)"
    
    def _optimize_content(self) -> str:
        """优化内容"""
        # 简单的内容优化模拟
        return "内容已优化：调整了段落结构和对话节奏"
    
    def _fallback_execution(self, task_description: str) -> str:
        """回退执行模式 - 当coding agent不可用时"""
        # 根据任务类型生成相应结果
        if "创建" in task_description and "小说" in task_description:
            return self._create_novel_structure()
        elif "写作" in task_description or "生成" in task_description:
            return self._generate_content()
        elif "添加角色" in task_description:
            return self._add_character()
        elif "发展情节" in task_description:
            return self._develop_plot()
        elif "检查完成度" in task_description:
            return self._check_completion()
        elif "优化内容" in task_description:
            return self._optimize_content()
        else:
            return f"任务已执行: {task_description}"
    
    def _generate_ai_content(self, ai_result: str) -> str:
        """处理AI生成的内容"""
        # 清理AI输出，提取实际的小说内容
        content = ai_result.strip()
        
        # 如果AI没有生成实际内容，使用预设内容
        if len(content) < 10:
            return self._generate_content()
        
        # 添加到小说文件
        with open(self.novel_file, 'a', encoding='utf-8') as f:
            f.write(f"\n\n{content}\n\n")
        
        # 更新字数统计
        content_word_count = len(content.replace('\n', '').replace(' ', ''))
        self.state["word_count"] += content_word_count
        self.state["tasks_completed"] += 1
        
        return f"AI生成了{content_word_count}字内容，总字数：{self.state['word_count']}"
    
    def _add_character_with_ai(self, ai_result: str) -> str:
        """使用AI结果添加角色"""
        # 解析AI输出中的角色信息
        char_info = ai_result.strip()
        if char_info:
            char_name = f"AI角色_{len(self.state['characters'])+1}"
            self.state["characters"][char_name] = {
                "description": char_info,
                "added_time": datetime.datetime.now().isoformat()
            }
            return f"AI添加了角色: {char_name}"
        else:
            return self._add_character()
    
    def _develop_plot_with_ai(self, ai_result: str) -> str:
        """使用AI结果发展情节"""
        plot_info = ai_result.strip()
        if plot_info:
            self.state["plot_points"].append(plot_info)
            return f"AI发展了情节: {plot_info[:50]}..."
        else:
            return self._develop_plot()
    
    def _optimize_content_with_ai(self, ai_result: str) -> str:
        """使用AI结果优化内容"""
        optimization_info = ai_result.strip()
        if optimization_info:
            return f"AI优化建议: {optimization_info[:100]}..."
        else:
            return self._optimize_content()
    
    def start_self_update(self):
        """开始自更新"""
        self.state["self_update_in_progress"] = True
        self.state["self_update_completed"] = False
        self.save_state()
        self.log_action("开始自更新", "标记自更新状态为进行中")
    
    def finish_self_update(self):
        """完成自更新并请求重启"""
        self.state["self_update_in_progress"] = False
        self.state["self_update_completed"] = True
        self.state["restart_requested"] = True
        self.save_state()
        self.log_action("自更新完成", "请求重启以应用最新代码")
        
        # 立即重启
        self.restart_script()
    
    def is_self_updating(self) -> bool:
        """检查是否正在自更新"""
        return self.state.get("self_update_in_progress", False)
    
    def is_writing_complete(self) -> bool:
        """检查写作是否完成"""
        return (self.state["completion_status"] == "已完成" or 
                self.state["word_count"] >= self.target_words)
    
    def get_next_task(self) -> str:
        """获取下一个任务"""
        if not self.novel_file.exists():
            return "创建小说基本结构"
        
        if self.state["word_count"] < self.target_words * 0.1:
            return "生成开头内容"
        elif self.state["word_count"] < self.target_words * 0.3:
            return "添加角色设定"
        elif self.state["word_count"] < self.target_words * 0.7:
            return "发展主要情节"
        elif self.state["word_count"] < self.target_words * 0.9:
            return "生成高潮内容"
        else:
            return "完成结尾写作"
    
    def autonomous_writing_loop(self):
        """自主写作循环 - 核心功能"""
        self.log_action("开始自主写作循环")
        
        iteration = 0
        max_iterations = 100  # 防止无限循环
        
        while not self.is_writing_complete() and iteration < max_iterations:
            iteration += 1
            
            # 检查是否正在自更新，如果是则暂停循环
            if self.is_self_updating():
                self.log_action("检测到自更新进行中", "暂停写作循环")
                time.sleep(1)
                continue
            
            # 获取下一个任务
            next_task = self.get_next_task()
            self.state["last_action"] = next_task
            
            # 执行任务
            result = self.exec_prompt(next_task)
            self.log_action(f"第{iteration}轮", result)
            
            # 保存状态
            self.save_state()
            
            # 每5轮检查一次完成度
            if iteration % 5 == 0:
                completion_check = self.exec_prompt("检查完成度")
                self.log_action("完成度检查", completion_check)
                
                if self.is_writing_complete():
                    break
            
            # 短暂暂停，避免过于频繁
            time.sleep(0.1)
        
        # 最终完成检查
        final_status = self._check_completion()
        self.log_action("写作循环结束", final_status)
        
        return self.state["word_count"], iteration
    
    def restart_script(self):
        """重启脚本"""
        self.log_action("重启脚本", "使用最新代码重新启动")
        self.save_state()
        
        # 获取当前脚本的完整路径和参数
        script_path = os.path.abspath(__file__)
        args = [sys.executable, script_path] + sys.argv[1:]
        
        # 重启脚本
        os.execv(sys.executable, args)
    
    def check_for_restart(self):
        """检查是否需要重启"""
        if self.state.get("restart_requested", False):
            self.state["restart_requested"] = False
            self.save_state()
            self.restart_script()
            return True
        return False
    
    def run(self):
        """运行自主写作系统"""
        print(f"=== 自主中文小说自动驾驶员启动 ===")
        print(f"目标字数: {self.target_words}")
        print(f"当前状态: {self.state['completion_status']}")
        
        # 检查是否刚完成自更新
        if self.state.get("self_update_completed", False):
            self.log_action("检测到自更新完成", "脚本已使用最新代码重启")
            self.state["self_update_completed"] = False
            self.state["self_update_in_progress"] = False
            self.save_state()
        
        print("=" * 50)
        
        try:
            # 检查是否需要重启
            if self.check_for_restart():
                return
            
            # 如果已经完成，询问是否重新开始
            if self.is_writing_complete():
                self.log_action("检测到已完成的小说", f"当前字数：{self.state['word_count']}")
                return
            
            # 开始自主写作循环
            final_words, iterations = self.autonomous_writing_loop()
            
            print(f"\n=== 写作完成 ===")
            print(f"最终字数: {final_words}")
            print(f"执行轮次: {iterations}")
            print(f"小说文件: {self.novel_file}")
            print(f"状态文件: {self.state_file}")
            print(f"日志文件: {self.log_file}")
            
        except KeyboardInterrupt:
            self.log_action("用户中断", "保存当前状态并退出")
            self.save_state()
        except Exception as e:
            self.log_action("发生错误", str(e))
            self.save_state()

def main():
    """主函数"""
    import argparse
    
    parser = argparse.ArgumentParser(description="自主中文小说自动驾驶员")
    parser.add_argument("--target-words", type=int, default=5000, help="目标字数 (默认: 5000)")
    parser.add_argument("--title", type=str, default="自动生成小说", help="小说标题")
    
    args = parser.parse_args()
    
    # 创建并运行自主写作系统
    autopilot = AutonomousNovelAutoPilot(target_words=args.target_words)
    autopilot.state["novel_title"] = args.title
    autopilot.run()

if __name__ == "__main__":
    main()