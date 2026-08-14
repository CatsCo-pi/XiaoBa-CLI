---
name: "verify-skill-identity-before-install"
description: "When a user asks to install a skill/artifact package, verify its identity by package name and path rather than fuzzy version-like matching, roll back any mistaken install first, and do not claim installation when the provided path is on a filesystem the current runtime cannot access (e.g., a Windows drive from a Linux cloud machine) — request a reachable copy instead."
user-invocable: true
x-xiaoba-capability-handle: "cap_772e819ce8b34344adfe2d6303987b66"
x-xiaoba-transition-id: "transition-9c9ad611-3a0d-437b-9f9b-c2032c5fb589"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-07-31/catscompany_cc_group_grp_1098.jsonl#turn-3:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-31/catscompany_cc_group_grp_1098.jsonl#turn-4:acceptance, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-31/catscompany_cc_group_grp_1098.jsonl#episode-episode:4:e7c8dcd1:settlement-2026-07-31T13:09:24.950Z"
---

# 安装 skill 前核验身份（verify-skill-identity-before-install）

## 触发条件
当用户要求安装某个 skill / artifact 包，并出现以下任一情形时适用：
- 用户纠正称某个 skill 被误认成其他类型（例如：artifact skill 被误当成生图 skill）；
- 用户提供一个本地路径（尤其是跨文件系统/跨设备的路径，如 Windows 盘符路径）要求安装；
- 需要按包名、路径等身份字段核验后才能安装。

## 行为准则
1. **按身份字段核验，不做模糊匹配**：以包名、路径、元数据等身份字段为准核验要安装的 skill；不要仅凭版本号片段（例如 "1014"）或相似字符串做匹配，避免装错对象。
2. **先回滚误装**：若之前已经误装，先回滚误装，再向用户确认正确来源后重新安装。
3. **不假装安装成功**：若用户提供的路径位于当前运行环境无法访问的文件系统（例如 Linux 云机无法访问 Windows E 盘路径），如实说明限制，不要声称已完成安装；请用户提供可达方式（例如把文件夹压缩成 zip 上传，或让含该盘的设备上线）。
4. **核验通过前不安装**：在拿到可达的路径/文件并完成身份核验之前，不执行安装。

## 边界与限制
- 仅适用于安装 skill / artifact 包时的身份核验与路径可达性处理；不泛化到任意文件下载或任意软件安装。
- 不继承剧集中的设备访问权限：不要假定当前环境可以访问用户其他机器（如 Windows E 盘）上的路径，也不要以未经核验的身份字段推断包的类型或用途。
- 用户正在纠正或迭代同一任务时，跟随用户的纠正，不沿用旧的匹配/安装结论。
- 本能力仅基于一次完成的对话回合，适用面窄，超出上述触发条件时不要套用。
