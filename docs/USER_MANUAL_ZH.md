# 城市供水管网智能漏损诊断系统 V1.0 操作手册



用于城市供水管网的压力异常分析和巡查候选管段排序，帮助运维人员安排人工复核。



## 1 安装与启动

Python 3.11 或以上。解压后双击 Windows start.bat，或运行 python start.py。Linux/macOS 可执行 sh start.sh。默认浏览器地址 http://127.0.0.1:8765。另一个系统同时运行时可使用 --port 8766。

独立安装：python start.py --install-dir <新的空目录> --install-only。完成后在安装目录启动。默认版只使用 Python 标准库。

## 2 业务操作

在左侧业务分析选择类型，载入模拟示例或导入 JSON。可在可视化表单修改字段、删除或添加列表记录，也可展开高级编辑修改 JSON。执行分析并保存后会产生报告。



## 3 压力与管段分析

实测压力 readings 与基准压力 baselines 是以测点编号为键的映射，单位 kPa。threshold_kpa 为正数。pipes 列表包含 id、start_sensor、end_sensor。

计算每个测点的基准压力减实测压力。超过或等于阈值时纳入异常列表；对管段两个端点的异常压降求和，按排查评分降序输出。

示例 12 个测点，阈值 15 kPa，5 个异常测点、7 个候选管段。P03 的评分 66 kPa，排在首位。

真实运行证据：evidence_local/pressure-report.json；pressure-input.html；pressure-result.html。



## 4 漏损特征匹配

observed 为实际残差映射；signatures 为候选场景到残差映射的字典。各候选与实测必须具有至少两个共同测点。

计算共同测点残差向量的余弦相似度，排除零范数及交集不足的候选。按相似度降序排列。

三个候选场景中 B01 相似度约 0.9997，B03 约 0.8502，B02 约 0.4521。

真实运行证据：evidence_local/signature-report.json；signature-input.html；signature-result.html。



## 历史和数据备份

进入历史记录，查询、复用、导出或删除指定报告。关停软件后备份 data/workbench.sqlite3。本地工作台只绑定 127.0.0.1。

## 使用边界

压力异常和相似度仅用于巡查排序，不提供现场确诊或漏损概率。EPANET/WNTR 仿真模块和 Streamlit 旧界面保留在扩展源码中，不是本地默认版必须安装的组件。

未经现场验证，不能将模拟验收结果作为行业准确率。

## 验收截图与报告

实际截图见 GitHub Actions https://github.com/jambestwick/aqua-leak-intelligence/actions/runs/51871588981 的 v1.0-browser-evidence artifact。软著交付 ZIP 含截图及操作说明书 PDF。
