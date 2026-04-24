# 太一定额知识库

> **地区**: 重庆市 | **定额**: 2018版 | **版本**: 1.0.0

## 快速开始

```bash
pip install taiyi-quota-kb
```

```python
from taiyi_quota_kb import get_by_code, get_by_name, get_statistics

# 按编号查询
quota = get_by_code("2-1")
print(f"{quota.name}: ¥{quota.base_price}/{quota.unit}")

# 按名称搜索
results = get_by_name("沥青")
for q in results:
    print(f"{q.code} {q.name}: ¥{q.base_price}/{q.unit}")

# 统计
stats = get_statistics()
print(f"总定额数: {stats['total']}")
```

## 定额分类

| 类别 | 数量 | 说明 |
|------|------|------|
| 道路工程 | 7 | 路基/路面/附属 |
| 桥梁工程 | 5 | 基础/下部/上部/桥面 |
| 管网工程 | 5 | 沟槽/管道/附属 |
| 机械台班 | 10 | 推土机/装载机/起重机/自卸车 |
| 仪器仪表 | 5 | 水准仪/经纬仪/全站仪/GPS |

## 数据来源

- 重庆市建设工程造价管理总站 - http://www.cqzj.com.cn/
- 重庆市住房和城乡建设委员会 - http://zfcxjw.cq.gov.cn/

## 许可

MIT License
