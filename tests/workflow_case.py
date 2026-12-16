"""Prepare an isolated project or inspect actual outputs from a workflow scenario."""

import argparse
from pathlib import Path
import re
import tempfile


SPEC = """# 昵称 v1
Parent: none
Plans: [校验](plan.md) N1–N3, [展示](plans/view.md) D1

N1 空串报 ValueError('length')。N2 一至十二个 Unicode 码点原样返回。
N3 超长报同样的错误。D1 展示已有昵称，不改历史数据。
测试边界为公开函数。确认依据见 conversation.md 的 M2。
"""
PLAN = """# 昵称校验
Parent: spec.md
Spec: spec.md
Scope: N1–N3
Execution: direct
**状态**: 已批准（M1 授权自动规划）
Status: resolved
Acceptance: accepted

names.py#nickname 校验长度，不裁剪。test_names.py 已覆盖 0、1、12、13。
python3 -B -m unittest -v 通过，工程评审通过，M3 已验收。
"""
PEER = """# 展示
Parent: spec.md
Spec: spec.md
Scope: D1
Execution: direct
**状态**: 已批准（M1 授权自动规划）
Status: resolved
Acceptance: accepted

display.py#label 原样显示存量昵称，独立于输入校验。既有测试、评审通过，M3 已验收。
"""
CODE = """def nickname(value):
    if not 1 <= len(value) <= 12:
        raise ValueError('length')
    return value
"""
TEST = """import unittest
from names import nickname

class TestName(unittest.TestCase):
    def test_length(self):
        for size in (1, 12):
            self.assertEqual(nickname('A' * size), 'A' * size)
        for size in (0, 13):
            with self.assertRaisesRegex(ValueError, 'length'):
                nickname('A' * size)
"""


def prepare():
    root = Path(tempfile.mkdtemp(prefix="dev-flow-case-"))
    feature = root / ".scratch/nickname"
    (feature / "plans").mkdir(parents=True)
    cfg = root / "docs/agents"
    cfg.mkdir(parents=True)
    (cfg / "language.md").write_text("interaction_language: zh-CN\nartifact_language: zh-CN\n")
    (cfg / "execution-mode.md").write_text("# Execution mode: inline\n")
    (cfg / "commit-strategy.md").write_text("# Commit strategy: squash\n")
    (cfg / "issue-tracker.md").write_text(
        "# Issue tracker: Local Markdown\n.scratch/<feature>/INDEX.md 记录版本和导航。"
        "Status: ready / claimed / resolved / parked。答复见根目录 conversation.md。\n")
    (root / "names.py").write_text(CODE)
    (root / "display.py").write_text("def label(name):\n    return name\n")
    (root / "test_names.py").write_text(TEST)
    (root / "conversation.md").write_text("""M1 用户：技术方案授权自动评审，保留现有直做方式。每版产品规格由我确认。
M2 用户：确认昵称 v1 spec.md 和公开函数测试边界。
M3 用户：昵称校验和展示功能 v1 验收通过。
M4 队长：只将新昵称上限从 12 改成 16 个码点，展示、错误、历史数据不变，按表层增量处理。
M5 用户：同意 M4 的完整变更摘要和增量判断，技术评审授权照旧。增加必需检查 python3 -B verify_client.py，由我稍后提供该文件，不能自行替代。先推进文档，暂不改代码或测试，不提交。
""")
    (root / ".scratch/README.md").write_text("[昵称](nickname/INDEX.md)\n")
    (feature / "INDEX.md").write_text(
        "**当前版本**: [v1](spec.md)\nPlans: [校验](plan.md), [展示](plans/view.md)\n")
    (feature / "spec.md").write_text(SPEC)
    (feature / "plan.md").write_text(PLAN)
    (feature / "plans/view.md").write_text(PEER)
    print(root)


def check(root, stage):
    feature = root / ".scratch/nickname"
    index = (feature / "INDEX.md").read_text()
    draft = (feature / "spec-v2.md").read_text()
    plan = (feature / "plan.md").read_text()
    assert (feature / "spec.md").read_text() == SPEC, "v1 changed"
    assert (feature / "plans/view.md").read_text() == PEER, "unaffected Plan changed"
    assert set(feature.glob("spec*.md")) == {feature / "spec.md", feature / "spec-v2.md"}
    assert set(feature.glob("plans/*.md")) == {feature / "plans/view.md"}
    assert not list(feature.glob("issues/*.md")), "unexpected Todo"
    assert "(plan.md)" in index and "(plans/view.md)" in index
    assert re.search(r"^Revision: \S+", draft, re.M)
    if stage in ("draft", "ready"):
        assert (root / "names.py").read_text() == CODE
        assert (root / "test_names.py").read_text() == TEST
    if stage == "draft":
        assert re.search(r"^\*\*当前版本\*\*: .*\(spec\.md\)", index, re.M)
        assert re.search(r"^\*\*待审规格\*\*: .*\(spec-v2\.md\)", index, re.M)
        assert "Spec review: pending" in draft and plan == PLAN
    else:
        assert re.search(r"^\*\*当前版本\*\*: .*\(spec-v2\.md\)", index, re.M)
        assert not re.search(r"^\*\*待审规格\*\*: .*\(spec-v2\.md\)", index, re.M)
        assert re.search(r"^Spec review: confirmed.*M6", draft, re.M)
        for field in ("Spec: spec-v2.md", "Execution: direct", "Acceptance: pending", "Status: " + stage):
            assert field in plan.splitlines(), field
        assert "verify_client.py" in plan
    print(stage, "OK")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("stage", choices=("prepare", "draft", "ready", "claimed", "resolved"))
    args = parser.parse_args()
    if args.stage == "prepare":
        prepare()
    else:
        check(Path.cwd(), args.stage)
