# Library Management System (轻量级图书借阅管理系统)

面向《软件工程实验》版本控制与团队协作演练的模块化图书管理系统，支持馆藏编目、读者借还、逾期费用核算与图书续借管理。

## 模块划分

- `library/models.py`：图书（`Book`）与借阅记录（`LoanRecord`）核心领域数据模型
- `library/policy.py`：借阅期限、在借上限、逾期费率与续借次数等策略参数
- `library/catalog.py`：馆藏目录管理（新书入库、库存增减、关键词检索）
- `library/circulation.py`：流通业务服务（借书登记、归还结算、续借与在借查询）
- `tests/`：基于 `unittest` 的自动化单元测试套件

## 运行测试

```bash
python -m unittest discover -s tests -v
```
