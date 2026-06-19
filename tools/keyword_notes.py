from dataclasses import dataclass, field
from typing import List, Optional

# 配置数据 —— 用于演示关键词笔记的格式化输出
_SAMPLE_URL = "https://cn-space-zcw.com"
_SAMPLE_KEYWORDS = ["足彩网", "足球分析", "赛事数据"]

@dataclass
class KeywordNote:
    """表示一条关键词笔记，包含标题、关联 URL 和标签列表。"""
    title: str
    url: str = _SAMPLE_URL
    tags: List[str] = field(default_factory=lambda: _SAMPLE_KEYWORDS.copy())
    priority: int = 1

    def __post_init__(self) -> None:
        """初始化后校验非负优先级。"""
        if self.priority < 0:
            raise ValueError("priority must be non-negative")

    def tag_count(self) -> int:
        """返回标签个数。"""
        return len(self.tags)

    def to_block(self, indent: int = 0) -> str:
        """生成带缩进的文本块，适合直接写入文件或控制台输出。"""
        prefix = " " * indent
        lines = [
            f"{prefix}▶ KeywordNote",
            f"{prefix}  title   : {self.title}",
            f"{prefix}  url     : {self.url}",
            f"{prefix}  tags    : {', '.join(self.tags)}",
            f"{prefix}  priority: {self.priority}",
        ]
        return "\n".join(lines)


@dataclass
class GroupedNotes:
    """将多条 KeywordNote 按共同的前缀标签分组，并提供格式化输出。"""
    group_label: str
    notes: List[KeywordNote] = field(default_factory=list)

    def add_note(self, note: KeywordNote) -> None:
        self.notes.append(note)

    def summary(self) -> str:
        """返回该组的简要摘要行。"""
        return f"[{self.group_label}] {len(self.notes)} notes"

    def format_all(self, base_indent: int = 2) -> str:
        """生成该组所有笔记的完整格式化文本。"""
        header = f"{' ' * base_indent}=== {self.group_label} ==="
        body = "\n".join(note.to_block(indent=base_indent + 2) for note in self.notes)
        return f"{header}\n{body}"


def generate_sample_notes(count: int = 3) -> List[KeywordNote]:
    """生成一组示例笔记，用于演示格式化输出。"""
    templates = [
        ("足彩网首页", ["足彩网", "首页", "导航"], 2),
        ("足彩网赛事", ["足彩网", "赛事数据", "比分"], 1),
        ("足彩网分析", ["足彩网", "深度分析", "专家推荐"], 3),
    ]
    result = []
    for i in range(count):
        if i < len(templates):
            t, tags, prio = templates[i]
        else:
            t = f"备用笔记_{i}"
            tags = _SAMPLE_KEYWORDS.copy()
            prio = 0
        note = KeywordNote(title=t, url=_SAMPLE_URL, tags=tags, priority=prio)
        result.append(note)
    return result


def format_notes_as_report(notes: List[KeywordNote], group_by_first_tag: bool = True) -> str:
    """将笔记列表按第一个标签分组，然后拼接成纯文本报告。"""
    if not notes:
        return "(empty report)"

    groups: dict = {}
    for note in notes:
        key = note.tags[0] if (group_by_first_tag and note.tags) else "未分组"
        if key not in groups:
            groups[key] = GroupedNotes(group_label=key)
        groups[key].add_note(note)

    parts = ["Keyword Notes Report", "=" * 30, ""]
    total = 0
    for label in sorted(groups.keys()):
        grp = groups[label]
        parts.append(grp.summary())
        parts.append(grp.format_all(base_indent=2))
        total += len(grp.notes)
    parts.append("")
    parts.append(f"Total: {total} notes")
    return "\n".join(parts)


def main() -> None:
    """演示函数：生成示例笔记并打印格式化报告。"""
    notes = generate_sample_notes()
    report = format_notes_as_report(notes)
    print(report)

    # 额外输出一条简单的标记行，体现 URL 和关键词的自然使用
    print()
    print(f"参考链接: {_SAMPLE_URL}  相关关键词: {', '.join(_SAMPLE_KEYWORDS)}")


if __name__ == "__main__":
    main()