# Restful Booker API Testing Project

## 项目简介

本项目是一个接口测试练习项目，基于 Restful Booker 订单接口场景，使用 Postman 完成接口调试、测试用例设计、测试执行记录、测试报告整理和待确认问题记录。

由于公开练习接口有时访问不稳定，项目内提供了一个本地 Mock API 服务，便于稳定复现鉴权、订单创建、查询、修改、删除等接口流程。

## 项目目标

- 熟悉接口测试基本流程
- 掌握 GET、POST、PUT、PATCH、DELETE 请求方法
- 使用 Postman 管理环境变量和接口集合
- 串联 token、booking_id 完成业务流程测试
- 设计并执行正常流程、异常参数、Token 鉴权、数据一致性等测试场景
- 整理接口测试报告和待确认问题记录

## 技术与工具

- Postman
- HTTP / JSON
- Python 本地 Mock API
- Excel 测试用例表
- Markdown 测试报告

## 目录结构

```text
.
├── README.md
├── .gitignore
├── docs/
│   ├── 01_API接口清单.md
│   ├── 02_Postman环境变量.md
│   ├── 03_接口测试报告.md
│   ├── 04_缺陷与待确认记录.md
│   ├── 05_简历项目描述.md
│   └── 06_本地Mock接口使用说明.md
├── mock-api/
│   ├── README.md
│   └── simple_booking_api.py
├── postman/
│   └── RestfulBooker.postman_collection.json
└── test-cases/
    └── RestfulBooker_API_Test_Cases.xlsx
```

## 覆盖接口

| 模块 | 请求方法 | 接口路径 | 说明 |
| --- | --- | --- | --- |
| 健康检查 | GET | `/ping` | 检查服务是否可用 |
| 鉴权 | POST | `/auth` | 获取 token |
| 订单查询 | GET | `/booking` | 查询订单 ID 列表 |
| 订单查询 | GET | `/booking/{booking_id}` | 查询订单详情 |
| 订单创建 | POST | `/booking` | 创建订单 |
| 订单修改 | PUT | `/booking/{booking_id}` | 完整修改订单 |
| 订单修改 | PATCH | `/booking/{booking_id}` | 部分修改订单 |
| 订单删除 | DELETE | `/booking/{booking_id}` | 删除订单 |

## 测试范围

本项目共设计并执行接口测试用例 30 条，覆盖：

- 正常业务流程
- 错误账号密码鉴权
- Token 缺失和 Token 错误
- 不存在订单 ID 查询
- 参数类型异常
- 请求体为空
- JSON 格式错误
- 创建后查询数据一致性
- 修改后查询数据一致性
- 删除后再次查询

## 测试结果

| 指标 | 数量 |
| --- | ---: |
| 测试用例总数 | 30 |
| 已执行用例数 | 30 |
| 通过用例数 | 28 |
| 失败用例数 | 0 |
| 待确认用例数 | 2 |
| 未执行用例数 | 0 |

待确认问题：

- `firstname` 为空时接口仍创建订单成功
- `checkin` 晚于 `checkout` 时接口仍创建订单成功

由于练习项目没有完整业务需求说明，上述问题暂记录为“待确认问题”，不直接判定为缺陷。

## 如何运行本地 Mock API

进入 `mock-api` 目录：

```powershell
cd mock-api
py simple_booking_api.py
```

启动成功后会看到：

```text
Local booking API running at http://127.0.0.1:8000
```

Postman 环境变量中设置：

```text
base_url = http://127.0.0.1:8000
token =
booking_id =
```

## Postman 使用方式

1. 打开 Postman。
2. 导入 `postman/RestfulBooker.postman_collection.json`。
3. 新建环境变量：
   - `base_url`
   - `token`
   - `booking_id`
4. 选择该环境。
5. 按顺序执行接口：

```text
Ping -> Create Token -> Create Booking -> Get Booking -> Update Booking -> Partial Update Booking -> Delete Booking
```

## 项目产出

- 接口清单：`docs/01_API接口清单.md`
- Postman 环境变量说明：`docs/02_Postman环境变量.md`
- 测试用例表：`test-cases/RestfulBooker_API_Test_Cases.xlsx`
- 测试报告：`docs/03_接口测试报告.md`
- 待确认问题记录：`docs/04_缺陷与待确认记录.md`
- Postman 集合：`postman/RestfulBooker.postman_collection.json`
- 本地 Mock API：`mock-api/simple_booking_api.py`

## 项目总结

通过本项目，完成了接口测试从接口分析、用例设计、Postman 调试、环境变量串联、测试执行记录到测试报告整理的完整流程。项目重点练习了 Token 鉴权、接口参数校验、数据一致性验证和异常场景分析，适合作为软件测试实习生接口测试方向的个人作品。

