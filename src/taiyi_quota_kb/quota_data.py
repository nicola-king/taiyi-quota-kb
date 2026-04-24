#!/usr/bin/env python3
"""重庆2018定额知识库 - 定额数据"""

from dataclasses import dataclass
from typing import Dict, List, Optional

@dataclass
class QuotaItem:
    """定额子目"""
    code: str
    name: str
    category: str
    sub_category: str
    unit: str
    labor: float = 0
    material: float = 0
    machine: float = 0
    base_price: float = 0
    note: str = ""

# 市政定额 - 道路工程
ROAD_QUOTAS = {
    "1-1": QuotaItem("1-1", "人工挖土方", "道路", "路基", "100m³", 2800, 0, 0, 2800),
    "1-2": QuotaItem("1-2", "机械挖土方", "道路", "路基", "1000m³", 1200, 0, 8500, 9700),
    "1-3": QuotaItem("1-3", "路基石方", "道路", "路基", "1000m³", 3000, 1400, 11500, 15900),
    "2-1": QuotaItem("2-1", "沥青混凝土路面", "道路", "路面", "1000㎡", 1700, 82000, 3300, 87000),
    "2-2": QuotaItem("2-2", "水泥混凝土路面", "道路", "路面", "1000㎡", 2100, 70000, 4000, 76100),
    "2-3": QuotaItem("2-3", "路缘石安装", "道路", "路面", "100m", 750, 3300, 180, 4230),
    "3-1": QuotaItem("3-1", "人行道铺装", "道路", "附属", "100㎡", 1200, 4500, 200, 5900),
}

# 市政定额 - 桥梁工程
BRIDGE_QUOTAS = {
    "4-1": QuotaItem("4-1", "钻孔灌注桩", "桥梁", "基础", "10m³", 4300, 7800, 12000, 24100),
    "4-2": QuotaItem("4-2", "扩大基础", "桥梁", "基础", "10m³", 2800, 5200, 3500, 11500),
    "5-1": QuotaItem("5-1", "桥墩浇筑", "桥梁", "下部", "10m³", 3500, 6800, 4200, 14500),
    "6-1": QuotaItem("6-1", "预应力混凝土梁", "桥梁", "上部", "10m³", 3600, 15000, 5000, 23600),
    "7-1": QuotaItem("7-1", "桥面铺装", "桥梁", "桥面", "100㎡", 1100, 18000, 2600, 21700),
}

# 市政定额 - 管网工程
PIPELINE_QUOTAS = {
    "8-1": QuotaItem("8-1", "沟槽开挖", "管网", "沟槽", "1000m³", 2500, 0, 6500, 9000),
    "8-2": QuotaItem("8-2", "沟槽回填", "管网", "沟槽", "1000m³", 1800, 0, 4200, 6000),
    "9-1": QuotaItem("9-1", "HDPE双壁波纹管DN500", "管网", "管道", "100m", 2200, 28000, 1500, 31700),
    "9-2": QuotaItem("9-2", "HDPE双壁波纹管DN800", "管网", "管道", "100m", 2800, 52000, 2000, 56800),
    "10-1": QuotaItem("10-1", "砖砌检查井", "管网", "附属", "座", 1500, 2800, 200, 4500),
}

# 机械台班
MACHINE_QUOTAS = {
    "990101005": QuotaItem("990101005", "履带式推土机50kW", "机械", "推土机", "台班", 0, 0, 367.85, 367.85),
    "990101020": QuotaItem("990101020", "履带式推土机90kW", "机械", "推土机", "台班", 0, 0, 620.81, 620.81),
    "990101040": QuotaItem("990101040", "履带式推土机165kW", "机械", "推土机", "台班", 0, 0, 1051.32, 1051.32),
    "990102005": QuotaItem("990102005", "轮式装载机1m³", "机械", "装载机", "台班", 0, 0, 580.50, 580.50),
    "990102015": QuotaItem("990102015", "轮式装载机3m³", "机械", "装载机", "台班", 0, 0, 980.50, 980.50),
    "990401008": QuotaItem("990401008", "汽车式起重机8t", "机械", "起重机", "台班", 0, 0, 580.50, 580.50),
    "990401025": QuotaItem("990401025", "汽车式起重机25t", "机械", "起重机", "台班", 0, 0, 1380.50, 1380.50),
    "990401040": QuotaItem("990401040", "汽车式起重机40t", "机械", "起重机", "台班", 0, 0, 1980.80, 1980.80),
    "990701005": QuotaItem("990701005", "自卸汽车5t", "机械", "自卸汽车", "台班", 0, 0, 380.50, 380.50),
    "990701025": QuotaItem("990701025", "自卸汽车25t", "机械", "自卸汽车", "台班", 0, 0, 1180.50, 1180.50),
}

# 仪器仪表
INSTRUMENT_QUOTAS = {
    "YQ-001": QuotaItem("YQ-001", "水准仪", "仪器", "测量", "台班", 0, 0, 50.00, 50.00),
    "YQ-002": QuotaItem("YQ-002", "经纬仪", "仪器", "测量", "台班", 0, 0, 80.00, 80.00),
    "YQ-003": QuotaItem("YQ-003", "全站仪", "仪器", "测量", "台班", 0, 0, 150.00, 150.00),
    "YQ-004": QuotaItem("YQ-004", "GPS接收机", "仪器", "测量", "台班", 0, 0, 200.00, 200.00),
    "YQ-005": QuotaItem("YQ-005", "测距仪", "仪器", "测量", "台班", 0, 0, 100.00, 100.00),
}

ALL_QUOTAS = {}
ALL_QUOTAS.update(ROAD_QUOTAS)
ALL_QUOTAS.update(BRIDGE_QUOTAS)
ALL_QUOTAS.update(PIPELINE_QUOTAS)
ALL_QUOTAS.update(MACHINE_QUOTAS)
ALL_QUOTAS.update(INSTRUMENT_QUOTAS)

FEE_RATES = {
    "safety_civilization": {"name": "安全文明施工费", "rate": 0.025, "base": "分部分项工程费"},
    "night_construction": {"name": "夜间施工费", "rate": 0.01, "base": "分部分项工程费"},
    "social_insurance": {"name": "社会保险费", "rate": 0.20, "base": "人工费"},
    "housing_fund": {"name": "住房公积金", "rate": 0.08, "base": "人工费"},
    "vat": {"name": "增值税", "rate": 0.09, "base": "税前造价"},
}

def get_by_code(code: str) -> Optional[QuotaItem]:
    return ALL_QUOTAS.get(code)

def get_by_name(name: str) -> List[QuotaItem]:
    return [q for q in ALL_QUOTAS.values() if name in q.name]

def get_by_category(category: str) -> List[QuotaItem]:
    return [q for q in ALL_QUOTAS.values() if q.category == category]

def get_statistics() -> Dict:
    return {
        "total": len(ALL_QUOTAS),
        "road": len(ROAD_QUOTAS),
        "bridge": len(BRIDGE_QUOTAS),
        "pipeline": len(PIPELINE_QUOTAS),
        "machine": len(MACHINE_QUOTAS),
        "instrument": len(INSTRUMENT_QUOTAS),
        "price_range": {
            "min": min(q.base_price for q in ALL_QUOTAS.values()),
            "max": max(q.base_price for q in ALL_QUOTAS.values()),
        }
    }
