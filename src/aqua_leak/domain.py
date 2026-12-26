"""Water monitoring business workflows with reproducible simulated examples."""
from math import isfinite
from .diagnosis import detect_pressure_events, rank_leak_candidates
from .signatures import rank_signatures

TITLE = "城市供水管网智能漏损诊断系统"
SHORT = "智慧水务"
DESCRIPTION = "压力异常筛查 · 管段排查排序 · 残差特征匹配"
MODES = {
    "pressure": {"name":"压力与管段分析","help":"输入测点实测压力、基准压力和管段端点；系统按照阈值筛查并按端点压降评分排序。",
                 "warning":"评分仅用于安排巡查，不能确认漏损位置或概率。"},
    "signature": {"name":"漏损特征匹配","help":"输入实测残差和候选场景残差特征；至少两个共同测点才能计算方向相似度。",
                  "warning":"相似度用于筛选候选场景，不等同于现场定位准确率。"},
}

def get_sample(mode):
    if mode == "pressure":
        baselines = {f"S{i:02}": 310 + i * 2 for i in range(1,13)}
        drops = [2,5,36,30,20,3,-2,4,18,25,1,0]
        readings = {k: v-drops[i] for i,(k,v) in enumerate(baselines.items())}
        keys=list(baselines)
        pipes=[{"id":f"P{i+1:02}","start_sensor":a,"end_sensor":b} for i,(a,b) in enumerate(zip(keys,keys[1:]))]
        return {"readings":readings,"baselines":baselines,"threshold_kpa":15,"pipes":pipes}
    if mode == "signature":
        return {"observed":{"S1":32,"S2":26,"S3":5,"S4":1},
                "signatures":{"B01":{"S1":30,"S2":25,"S3":4,"S4":1},
                              "B02":{"S1":6,"S2":14,"S3":28,"S4":21},
                              "B03":{"S1":18,"S2":10,"S3":8,"S4":12}}}
    raise KeyError(mode)

def unique_ids(values):
    if any(not isinstance(v,str) or not v.strip() for v in values) or len(values)!=len(set(values)):
        raise ValueError("编号必须是唯一的非空字符串")

def pressure_values(mapping):
    if not isinstance(mapping,dict) or not mapping or len(mapping)>10000:
        raise ValueError("测点表必须包含 1 至 10000 条记录")
    unique_ids(list(mapping))
    if any(not isinstance(v,(int,float)) or isinstance(v,bool) or not isfinite(v) or not 0 <= v <= 100000 for v in mapping.values()):
        raise ValueError("压力必须是 0 至 100000 的有限数字（kPa）")

def calculate(mode,data):
    if mode == "pressure":
        readings,baselines,pipes=data["readings"],data["baselines"],data["pipes"]
        pressure_values(readings);pressure_values(baselines)
        if set(readings)!=set(baselines):raise ValueError("实测和基准测点必须一一对应")
        if not isinstance(pipes,list) or not pipes or len(pipes)>10000:raise ValueError("管段数量无效")
        unique_ids([p["id"] for p in pipes])
        for p in pipes:
            a,b=p["start_sensor"],p["end_sensor"]
            if a==b or a not in readings or b not in readings:raise ValueError("管段端点必须是两个不同的有效测点")
        threshold=data["threshold_kpa"]
        if isinstance(threshold,bool) or not isinstance(threshold,(int,float)):raise ValueError("阈值必须是数字")
        events=detect_pressure_events(readings,baselines,threshold)
        candidates=rank_leak_candidates(events,pipes)
        return {"测点数量":len(readings),"异常测点":len(events),"候选管段":len(candidates),
                "压力异常明细":events,"管段排查顺序":candidates}
    if mode == "signature":
        observed, signatures=data["observed"],data["signatures"]
        if not isinstance(observed,dict) or not 2<=len(observed)<=10000:raise ValueError("至少两个有效实测残差")
        if not isinstance(signatures,dict) or not 1<=len(signatures)<=1000:raise ValueError("候选库不能为空且至多1000条")
        unique_ids(list(observed));unique_ids(list(signatures))
        for mapping in [observed,*signatures.values()]:
            if not isinstance(mapping,dict) or not mapping:raise ValueError("残差必须为映射表")
            if any(not isinstance(v,(int,float)) or isinstance(v,bool) or not isfinite(v) or abs(v)>100000 for v in mapping.values()):raise ValueError("无效残差")
        matches=rank_signatures(observed,signatures)
        if not matches:raise ValueError("无可比较的候选，请确认共同测点和非零特征")
        return {"候选数量":len(matches),"场景排序":matches}
    raise KeyError(mode)
