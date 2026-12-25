"""Local demonstration dashboard with persistent analysis history."""
import json
import sqlite3
from pathlib import Path

TITLE="城市供水管网智能漏损诊断系统"
SAMPLE=json.loads("{\"readings\":{\"S1\":280},\"baselines\":{\"S1\":310},\"pipes\":[{\"id\":\"P1\",\"start_sensor\":\"S1\",\"end_sensor\":\"S2\"}]}")

def analyze(data):
    from aqua_leak import detect_pressure_events, rank_leak_candidates
    events=detect_pressure_events(data["readings"],data["baselines"],data.get("threshold_kpa",15))
    return {"events":events,"candidates":rank_leak_candidates(events,data["pipes"])}

def save_report(db_path, data, result):
    with sqlite3.connect(db_path) as db:
        db.execute("CREATE TABLE IF NOT EXISTS reports (id INTEGER PRIMARY KEY, created TEXT DEFAULT CURRENT_TIMESTAMP, input TEXT NOT NULL, result TEXT NOT NULL)")
        db.execute("INSERT INTO reports(input,result) VALUES (?,?)",(json.dumps(data,ensure_ascii=False),json.dumps(result,ensure_ascii=False)))

def history(db_path):
    with sqlite3.connect(db_path) as db:
        db.execute("CREATE TABLE IF NOT EXISTS reports (id INTEGER PRIMARY KEY, created TEXT DEFAULT CURRENT_TIMESTAMP, input TEXT NOT NULL, result TEXT NOT NULL)")
        return db.execute("SELECT id,created,result FROM reports ORDER BY id DESC LIMIT 50").fetchall()

def main():
    import streamlit as st
    st.set_page_config(page_title=TITLE,layout="wide")
    with st.sidebar:
        st.header("业务工作台")
        st.caption("V1.0 候选版")
        st.write("数据录入 · 专业分析 · 历史记录")
        st.caption("本地 SQLite 存储")
    st.title(TITLE)
    st.caption("本地演示 · 示例为合成数据 · 结果须经专业人员复核")
    db_path=Path("reports.sqlite3")
    st.subheader("压力监测与管段台账")
    sensors=st.data_editor([{"sensor":"S1","observed":280.0,"baseline":310.0},{"sensor":"S2","observed":300.0,"baseline":310.0}],num_rows="dynamic",key="sensors")
    pipes=st.data_editor(SAMPLE["pipes"],num_rows="dynamic",key="pipes")
    threshold=st.number_input("压降阈值 (kPa)",min_value=0.1,value=15.0)
    data={"readings":{r["sensor"]:r["observed"] for r in sensors},"baselines":{r["sensor"]:r["baseline"] for r in sensors},"pipes":pipes,"threshold_kpa":threshold}
    if st.button("执行分析"):
        try:
            result=analyze(data)
            save_report(db_path,data,result)
            st.metric("异常测点",len(result["events"]))
            st.dataframe(result["events"])
            st.subheader("疑似管段排序")
            st.dataframe(result["candidates"])
            st.session_state["latest_report"]=result
        except (ValueError,TypeError,KeyError,OverflowError) as exc:
            st.error(str(exc))
    if "pending_signature_editor" in st.session_state:
        st.session_state["signature_editor"]=st.session_state.pop("pending_signature_editor")
        st.success("仿真特征库已生成并载入匹配模块")
    with st.expander("多测点特征匹配"):
        from aqua_leak.signatures import rank_signatures
        raw_signatures=st.text_area("仿真残差特征库（JSON，kPa）",json.dumps(st.session_state.get("generated_signatures",{"B":{"S1":30,"S2":10},"C":{"S1":10,"S2":30}}),ensure_ascii=False),key="signature_editor")
        if st.button("匹配漏损场景"):
            try:
                observed={s:float(data["baselines"][s])-float(v) for s,v in data["readings"].items()}
                matches=rank_signatures(observed,json.loads(raw_signatures))
                save_report(db_path,{"observed_residuals":observed,"signatures":json.loads(raw_signatures)},{"matches":matches})
                st.dataframe(matches)
            except (ValueError,TypeError,KeyError) as exc:
                st.error(str(exc))
    with st.expander("管网模型仿真"):
        from aqua_leak.scenarios import generate_signatures
        from tempfile import TemporaryDirectory
        uploaded=st.file_uploader("EPANET 管网文件",type=["inp"])
        nodes=st.text_input("候选节点（逗号分隔）","B,C")
        sensor_names=st.text_input("压力测点（逗号分隔）","A,B,C")
        coefficient=st.number_input("漏损系数",min_value=0.000001,value=0.001,format="%.6f")
        if st.button("生成仿真特征库") and uploaded is not None:
            try:
                with TemporaryDirectory() as directory:
                    path=Path(directory)/"network.inp"
                    path.write_bytes(uploaded.getvalue())
                    result=generate_signatures(path,[s.strip() for s in nodes.split(",") if s.strip()],[s.strip() for s in sensor_names.split(",") if s.strip()],coefficient)
                st.session_state["generated_signatures"]=result["signatures_kpa"]
                st.session_state["pending_signature_editor"]=json.dumps(result["signatures_kpa"],ensure_ascii=False)
                save_report(db_path,{"nodes":nodes,"sensors":sensor_names,"coefficient":coefficient},result)
                st.rerun()
            except Exception as exc:
                st.error(f"仿真失败：{exc}")
    if "latest_report" in st.session_state:
        st.download_button("下载最近基础分析报告",json.dumps(st.session_state["latest_report"],ensure_ascii=False,indent=2),file_name="report.json",mime="application/json")
    st.subheader("最近分析记录")
    for ident,created,result in history(db_path):
        with st.expander(f"{ident} · {created}"):
            st.json(json.loads(result))

if __name__=="__main__": main()
